import csv, importlib.util, io, json, os, pathlib, subprocess, tempfile, unittest
ROOT=pathlib.Path(__file__).resolve().parents[1]
class Exercises(unittest.TestCase):
 def module(self,name):
  p=ROOT/name;self.assertTrue(p.exists(),f'Brak implementacji {name}')
  spec=importlib.util.spec_from_file_location('exercise',p);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
 def test_duplicates_keep_first_occurrence_order(self):
  f=self.module('duplicates.py').find_duplicates
  self.assertEqual(f([2,1,1,2]),[2,1]);self.assertEqual(f([1,1,1]),[1]);self.assertEqual(f([]),[])
 def test_duplicates_accept_unhashable_items(self):
  f=self.module('duplicates.py').find_duplicates
  self.assertEqual(f([[2],[1],[1],[2]]),[[2],[1]])
 def test_csv_quotes_and_unicode_round_trip(self):
  self.assertTrue((ROOT/'json-to-csv.py').exists(),'Brak konwertera')
  data={'users':[{'id':1,'name':'Żaneta, "A"','email':'a@example.com','roles':['admin','user']}]}
  with tempfile.TemporaryDirectory() as d:
   a=pathlib.Path(d)/'a.json';b=pathlib.Path(d)/'b.csv';a.write_text(json.dumps(data),encoding='utf-8')
   p=subprocess.run(['python3',str(ROOT/'json-to-csv.py'),str(a),str(b)],capture_output=True,text=True)
   self.assertEqual(p.returncode,0,p.stderr)
   rows=list(csv.DictReader(io.StringIO(b.read_text(encoding='utf-8'))));self.assertEqual(rows[0]['name'],'Żaneta, "A"');self.assertEqual(json.loads(rows[0]['roles']),['admin','user'])
if __name__=='__main__':unittest.main(verbosity=2)
