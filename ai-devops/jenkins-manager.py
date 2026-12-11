#!/usr/bin/env python3
"""Jenkins API: list, status JOB, build JOB [--param KEY=VALUE]."""
import argparse
import base64
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request

class JenkinsError(Exception):
    pass

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None

class JenkinsClient:
    def __init__(self, base_url, user='', token='', timeout=15):
        parsed = urllib.parse.urlsplit(base_url)
        if parsed.scheme not in ('http', 'https') or not parsed.hostname or parsed.username or parsed.password or parsed.query or parsed.fragment:
            raise JenkinsError('JENKINS_URL musi być URL http(s) bez hasła, query i fragmentu.')
        if bool(user) != bool(token):
            raise JenkinsError('Ustaw razem JENKINS_USER i JENKINS_TOKEN albo pomiń oba dla odczytu anonimowego.')
        self.base_url = base_url.rstrip('/') + '/'
        self.timeout = timeout
        self.auth = 'Basic ' + base64.b64encode((user + ':' + token).encode()).decode() if user else None
        self.opener = urllib.request.build_opener(NoRedirect())

    def request(self, path, data=None):
        headers = {'Accept': 'application/json'}
        if self.auth:
            headers['Authorization'] = self.auth
        if data is not None:
            headers['Content-Type'] = 'application/x-www-form-urlencoded'
        request = urllib.request.Request(self.base_url + path, data=data, headers=headers)
        try:
            with self.opener.open(request, timeout=self.timeout) as response:
                payload = response.read()
                return payload, response.headers
        except urllib.error.HTTPError as error:
            reason = {401: 'Błąd autoryzacji', 403: 'Brak uprawnień lub wymagany crumb',
                      404: 'Nie znaleziono zadania lub endpointu'}.get(error.code, 'Żądanie odrzucone; przekierowania są wyłączone')
            raise JenkinsError('HTTP {}: {}'.format(error.code, reason)) from None
        except (urllib.error.URLError, TimeoutError, OSError):
            raise JenkinsError('Nie można połączyć się z Jenkins; sprawdź adres, TLS i timeout.') from None

    def json(self, path):
        payload, _ = self.request(path)
        try:
            return json.loads(payload)
        except (ValueError, UnicodeError):
            raise JenkinsError('Odpowiedź nie zawiera poprawnego JSON.') from None

    @staticmethod
    def job_path(name):
        parts = name.split('/')
        if not name or any(part in ('', '.', '..') for part in parts):
            raise JenkinsError('Podaj nazwę zadania lub Folder/Job, bez pustych segmentów.')
        return ''.join('job/' + urllib.parse.quote(part, safe='') + '/' for part in parts)

    def jobs(self, parent=''):
        prefix = self.job_path(parent) if parent else ''
        data = self.json(prefix + 'api/json?tree=jobs[name,_class]')
        for job in data.get('jobs', []):
            name = parent + '/' + job['name'] if parent else job['name']
            kind = job.get('_class', '')
            if 'Folder' in kind or 'MultiBranch' in kind or 'OrganizationFolder' in kind:
                yield from self.jobs(name)
            else:
                yield name

    def status(self, name):
        path = self.job_path(name)
        if not self.json(path + 'api/json').get('lastBuild'):
            return None
        return self.json(path + 'lastBuild/api/json')

    def build(self, name, parameters=None):
        endpoint = 'buildWithParameters' if parameters else 'build'
        body = urllib.parse.urlencode(parameters or {}).encode()
        _, headers = self.request(self.job_path(name) + endpoint, body)
        return headers.get('Location', 'Przyjęto żądanie uruchomienia.')

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--url', default=os.environ.get('JENKINS_URL', 'http://localhost:8080'))
    parser.add_argument('--timeout', type=float, default=15)
    sub = parser.add_subparsers(dest='command', required=True)
    sub.add_parser('list')
    sub.add_parser('status').add_argument('job')
    build = sub.add_parser('build'); build.add_argument('job'); build.add_argument('--param', action='append', default=[])
    args = parser.parse_args()
    try:
        if args.timeout <= 0:
            raise JenkinsError('Timeout musi być dodatni.')
        client = JenkinsClient(args.url, os.environ.get('JENKINS_USER', ''), os.environ.get('JENKINS_TOKEN', ''), args.timeout)
        if args.command == 'list':
            print('\n'.join(client.jobs()))
        elif args.command == 'status':
            status = client.status(args.job)
            print(json.dumps(status, ensure_ascii=False, indent=2) if status is not None else 'Brak buildów.')
        else:
            parameters = {}
            for parameter in args.param:
                if '=' not in parameter or not parameter.split('=', 1)[0]:
                    raise JenkinsError('Parametr musi mieć format KEY=VALUE.')
                key, value = parameter.split('=', 1); parameters[key] = value
            print(client.build(args.job, parameters))
        return 0
    except (JenkinsError, KeyError, TypeError):
        error = sys.exc_info()[1]
        print(str(error) if isinstance(error, JenkinsError) else 'Nieprawidłowa struktura danych Jenkins API.', file=sys.stderr)
        return 1

if __name__ == '__main__':
    sys.exit(main())
