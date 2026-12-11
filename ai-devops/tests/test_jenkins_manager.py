import base64, json, os, pathlib, subprocess, threading, unittest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
ROOT=pathlib.Path(__file__).resolve().parents[1]
class Handler(BaseHTTPRequestHandler):
 def log_message(self,*a):pass
 def do_GET(self):
  if self.headers.get('Authorization')!='Basic '+base64.b64encode(b'tester:test-token').decode():self.send_response(401);self.end_headers();return
  if self.path.startswith('/api/json'):data={'jobs':[{'name':'Folder A','_class':'com.cloudbees.hudson.plugins.folder.Folder'},{'name':'NoBuild','_class':'hudson.model.FreeStyleProject'}]}
  elif self.path.startswith('/job/Folder%20A/api/json'):data={'jobs':[{'name':'x #1','_class':'org.jenkinsci.plugins.workflow.job.WorkflowJob'}]}
  elif self.path=='/job/Folder%20A/job/x%20%231/api/json':data={'lastBuild':{'number':7}}
  elif self.path=='/job/Folder%20A/job/x%20%231/lastBuild/api/json':data={'number':7,'result':None,'building':True}
  elif self.path=='/job/NoBuild/api/json':data={'lastBuild':None}
  elif self.path=='/job/Redirect/api/json':self.send_response(302);self.send_header('Location','http://example.invalid/');self.end_headers();return
  elif self.path=='/job/Denied/api/json':self.send_response(403);self.end_headers();return
  else:self.send_response(404);self.end_headers();return
  self.send_response(200);self.send_header('Content-Type','application/json');self.end_headers();self.wfile.write(json.dumps(data).encode())
 def do_POST(self):
  body=self.rfile.read(int(self.headers.get('Content-Length',0))).decode()
  auth=self.headers.get('Authorization')=='Basic '+base64.b64encode(b'tester:test-token').decode()
  good=auth and ((self.path=='/job/Folder%20A/job/x%20%231/build' and not body) or (self.path=='/job/Folder%20A/job/x%20%231/buildWithParameters' and body=='MODE=a%26b'))
  self.send_response(201 if good else 400)
  if good:self.send_header('Location','/queue/item/5/')
  self.end_headers()
class ClientTests(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.server=ThreadingHTTPServer(('127.0.0.1',0),Handler);cls.thread=threading.Thread(target=cls.server.serve_forever,daemon=True);cls.thread.start()
 @classmethod
 def tearDownClass(cls):cls.server.shutdown();cls.server.server_close();cls.thread.join()
 def call(self,*args,token='test-token'):
  self.assertTrue((ROOT/'jenkins-manager.py').exists(),'Brak implementacji klienta')
  env={**os.environ,'JENKINS_URL':f'http://127.0.0.1:{self.server.server_port}','JENKINS_USER':'tester','JENKINS_TOKEN':token}
  return subprocess.run(['python3',str(ROOT/'jenkins-manager.py'),*args],capture_output=True,text=True,env=env,timeout=10)
 def test_recursive_list_and_encoding(self):
  p=self.call('list');self.assertEqual(p.returncode,0,p.stderr);self.assertEqual(p.stdout.splitlines(),['Folder A/x #1','NoBuild'])
 def test_running_status(self):
  p=self.call('status','Folder A/x #1');self.assertEqual(p.returncode,0,p.stderr);self.assertEqual(json.loads(p.stdout),{'number':7,'result':None,'building':True})
 def test_no_build(self):
  p=self.call('status','NoBuild');self.assertEqual(p.returncode,0,p.stderr);self.assertIn('Brak buildów',p.stdout)
 def test_build_post_and_parameters(self):
  for args in [[],['--param','MODE=a&b']]:
   p=self.call('build','Folder A/x #1',*args);self.assertEqual(p.returncode,0,p.stderr);self.assertIn('/queue/item/5/',p.stdout)
 def test_http_errors_and_no_secret_leak(self):
  for job,token,code in [('NoBuild','wrong-secret',401),('Denied','test-token',403),('Missing','test-token',404),('Redirect','test-token',302)]:
   p=self.call('status',job,token=token);self.assertEqual(p.returncode,1);self.assertIn(str(code),p.stderr);self.assertNotIn(token,p.stderr)
if __name__=='__main__':unittest.main(verbosity=2)
