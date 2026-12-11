import gzip, os, pathlib, shutil, subprocess, tempfile, unittest
ROOT=pathlib.Path(__file__).resolve().parents[1]
class Scripts(unittest.TestCase):
 def test_docker_already_running(self):
  with tempfile.TemporaryDirectory() as d:
   p=pathlib.Path(d)/'docker';p.write_text('#!/bin/sh\n[ "$1" = info ]\n');p.chmod(0o755)
   x=subprocess.run(['bash',str(ROOT/'check_docker.sh')],env={**os.environ,'PATH':d+':/usr/bin:/bin'},capture_output=True,text=True)
   self.assertEqual(x.returncode,0,x.stderr);self.assertIn('Docker działa',x.stdout)
 def test_docker_start_on_macos(self):
  with tempfile.TemporaryDirectory() as d:
   p=pathlib.Path(d)
   for name,text in {'docker':'#!/bin/sh\n[ -f "$TEST_STATE" ]\n','uname':'#!/bin/sh\necho Darwin\n','open':'#!/bin/sh\n[ "$1" = -a ] && [ "$2" = Docker ] && touch "$TEST_STATE"\n'}.items():
    f=p/name;f.write_text(text);f.chmod(0o755)
   x=subprocess.run(['bash',str(ROOT/'check_docker.sh')],env={**os.environ,'PATH':d+':/usr/bin:/bin','TEST_STATE':str(p/'started')},capture_output=True,text=True)
   self.assertEqual(x.returncode,0,x.stderr);self.assertTrue((p/'started').exists());self.assertIn('uruchomiony',x.stdout)
 def test_powershell_backup_success_and_failure(self):
  pwsh=os.environ.get('PWSH') or shutil.which('pwsh')
  if not pwsh:self.skipTest('Ustaw PWSH na PowerShell 7')
  for code in [0,2]:
   with self.subTest(exit=code),tempfile.TemporaryDirectory() as d:
    p=pathlib.Path(d);fake=p/'mysqldump';fake.write_text('#!/bin/sh\nprintf "CREATE TABLE test (id INT);\\n"\nexit '+str(code)+'\n');fake.chmod(0o755)
    x=subprocess.run([pwsh,'-NoLogo','-NoProfile','-File',str(ROOT/'backup-db.ps1'),'-BackupDir',str(p/'backups')],env={**os.environ,'PATH':d+':'+os.environ['PATH']},capture_output=True,text=True,timeout=20)
    files=list((p/'backups').glob('*.gz'))
    if code==0:
     self.assertEqual(x.returncode,0,x.stderr);self.assertEqual(len(files),1);self.assertEqual(gzip.decompress(files[0].read_bytes()),b'CREATE TABLE test (id INT);\n')
    else:self.assertEqual(x.returncode,1);self.assertEqual(files,[])
 def test_powershell_relative_dir_after_set_location(self):
  pwsh=os.environ.get('PWSH') or shutil.which('pwsh')
  if not pwsh:self.skipTest('Ustaw PWSH na PowerShell 7')
  with tempfile.TemporaryDirectory() as d:
   p=pathlib.Path(d);(p/'sub').mkdir()
   fake=p/'mysqldump';fake.write_text('#!/bin/sh\nprintf "SELECT 1;\\n"\n');fake.chmod(0o755)
   command="Set-Location '"+str(p/'sub')+"'; & '"+str(ROOT/'backup-db.ps1')+"' -BackupDir './backups'"
   x=subprocess.run([pwsh,'-NoLogo','-NoProfile','-Command',command],cwd=d,env={**os.environ,'PATH':d+':'+os.environ['PATH']},capture_output=True,text=True,timeout=20)
   self.assertEqual(x.returncode,0,x.stderr)
   files=list((p/'sub/backups').glob('*.gz'));self.assertEqual(len(files),1)
   self.assertEqual(gzip.decompress(files[0].read_bytes()),b'SELECT 1;\n')
if __name__=='__main__':unittest.main(verbosity=2)
