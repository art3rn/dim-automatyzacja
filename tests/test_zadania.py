"""Próby całych skryptów: wejścia, wynik, status procesu i pliki UTF-8."""
import os
from pathlib import Path
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
GROOVY = os.environ.get('GROOVY', 'groovy')
FOLDERS = {2:'02-zmienne',3:'03-petle',4:'04-srednia',5:'05-silnia',6:'06-pliki',7:'07-katalogi',8:'08-dane',9:'09-szereg',10:'10-lodowka',11:'11-promocje',12:'12-logi',13:'13-czasy',14:'14-konfiguracje',15:'15-wydanie'}

class Zadania(unittest.TestCase):
    def run_script(self, nr, args=(), stdin='', files=None):
        script=ROOT/'zadania'/FOLDERS[nr]/'Main.groovy'
        self.assertTrue(script.is_file(), f'Brak implementacji zadania {nr}')
        with tempfile.TemporaryDirectory() as tmp:
            cwd=Path(tmp)
            for name,content in (files or {}).items():
                p=cwd/name; p.parent.mkdir(parents=True,exist_ok=True); p.write_text(content,encoding='utf-8')
            p=subprocess.run([GROOVY,str(script),*args],cwd=cwd,input=stdin,text=True,capture_output=True,timeout=25)
            generated={str(f.relative_to(cwd)):f.read_text(encoding='utf-8') for f in cwd.rglob('*') if f.is_file()}
            self.assertNotIn('Exception',p.stderr, p.stderr)
            return p,generated

    def test_02_zmienne_argumenty(self):
        p,_=self.run_script(2,['Ala','Nowak']); self.assertEqual(p.returncode,0)
        for value in ['1','7.1','5.2','true','Jakiś tekst','Inny tekst','Ala','Nowak']: self.assertIn(value,p.stdout)

    def test_03_for_i_join_bez_koncowego_przecinka(self):
        p,_=self.run_script(3,['3','-1','10']); self.assertEqual(p.stdout,'3, -1, 10\n')
        p,_=self.run_script(3,['--join','3','-1','10']); self.assertEqual(p.stdout,'3, -1, 10\n')
        p,_=self.run_script(3); self.assertEqual(p.stdout,'\n')
        p,_=self.run_script(3,['--join']); self.assertEqual(p.stdout,'\n')

    def test_04_srednia_walidacja(self):
        p,_=self.run_script(4,['2','3']); self.assertIn('2.5',p.stdout); self.assertEqual(p.returncode,0)
        p,_=self.run_script(4,['-2.5','1.5']); self.assertIn('-0.5',p.stdout)
        for args in [[],['2'],['abc','3'],['NaN','3']]:
            p,_=self.run_script(4,args); self.assertNotEqual(p.returncode,0)

    def test_05_silnia_zero_duza_liczba_i_bledy(self):
        p,_=self.run_script(5,['0','5','21']); self.assertEqual(p.returncode,0)
        for text in ['Silnia liczby 0 to: 1','Silnia liczby 5 to: 120','Silnia liczby 21 to: 51090942171709440000']: self.assertIn(text,p.stdout)
        p,_=self.run_script(5,['-1','2.5','abc','3']); self.assertNotEqual(p.returncode,0); self.assertIn('Silnia liczby 3 to: 6',p.stdout)

    def test_06_odczyt_dopisanie_i_tworzenie(self):
        p,f=self.run_script(6,['both','example.txt','Nowa linia'],files={'example.txt':'Pierwsza linia\n'})
        self.assertEqual(f['example.txt'],'Pierwsza linia\nNowa linia\n'); self.assertIn('Pierwsza linia',p.stdout)
        p,f=self.run_script(6,['append','nowy.txt','Zażółć']); self.assertEqual(f['nowy.txt'],'Zażółć\n')
        p,f=self.run_script(6,['read','brak.txt']); self.assertIn('Plik nie istnieje.',p.stdout); self.assertNotIn('brak.txt',f)

    def test_07_tworzenie_i_listowanie_katalogow(self):
        p,f=self.run_script(7,['both','nowy/podkatalog']); self.assertEqual(p.returncode,0); self.assertIn('utworzony',p.stdout)
        p,f=self.run_script(7,['list','.'],files={'a.txt':'a','pod/b.txt':'b'})
        self.assertIn('a.txt (Plik)',p.stdout); self.assertIn('pod (Katalog)',p.stdout)
        p,_=self.run_script(7,['list','zwykly.txt'],files={'zwykly.txt':'tekst'}); self.assertNotEqual(p.returncode,0)

    def test_08_sort_unique_plik_i_konsola(self):
        p,_=self.run_script(8,['sort'],stdin='gruszka, jablko, banan\n'); self.assertIn('[banan, gruszka, jablko]',p.stdout)
        p,_=self.run_script(8,['unique','dane.txt'],files={'dane.txt':'a, b, a, b, c'}); self.assertIn('[a, b, c]',p.stdout)
        p,_=self.run_script(8,['sort','dane.txt'],files={'dane.txt':''}); self.assertIn('[]',p.stdout)
        p,_=self.run_script(8,['nieznana'],stdin='a,b\n'); self.assertNotEqual(p.returncode,0)
        p,_=self.run_script(8,['sort','brakujacy.txt']); self.assertNotEqual(p.returncode,0); self.assertIn('Plik nie istnieje: brakujacy.txt',p.stdout)

    def test_09_szereg_arytmetyka_i_walidacja(self):
        p,_=self.run_script(9,['1','2','3']); self.assertEqual(p.returncode,0)
        self.assertIn('to: 1.0',p.stdout); self.assertIn('to: 1.5',p.stdout); self.assertIn('to: 1.8333333333333333',p.stdout)
        for args in [[],['0'],['-2'],['abc']]:
            p,_=self.run_script(9,args); self.assertNotEqual(p.returncode,0)

    def test_10_lodowka_trzy_przypadki_i_zastapienie(self):
        p,_=self.run_script(10)
        self.assertEqual(p.stdout,'nalesniki: możesz przygotować!\nomlet: możesz przygotować!\ntosty: dokup tylko chleb\nsalatka: brakuje pomidor, ogorek\n')
        p,_=self.run_script(10,['jajka','ser','chleb']); self.assertIn('nalesniki: brakuje mleko, maka',p.stdout); self.assertIn('tosty: możesz przygotować!',p.stdout)
        p,_=self.run_script(10,['jajka','mleko','maka','ser','chleb']); self.assertIn('tosty: możesz przygotować!',p.stdout)

    def test_11_promocje_kolejnosc_prog_i_zero(self):
        p,_=self.run_script(11)
        for line in ['Sam rabat: 80.0 zł','Sam kupon: 90 zł','Najpierw rabat: 70.0 zł','Najpierw kupon: 72.0 zł','Próg przed rabatem: 76.0 zł','Rabat przed progiem: 88.0 zł','Kupon bez ograniczenia dla 5: -5 zł','Kupon dla 5: 0 zł','Kupon dla 10: 0 zł','Bez promocji: 100 zł']: self.assertIn(line,p.stdout)

    def test_12_logi_dokladny_poziom_kolejnosc_i_raport(self):
        log='10:00 INFO Start\n10:01 ERROR Brak połączenia z bazą\n10:02 ERROR Brak miejsca na dysku\n10:03 ERROR Brak połączenia z bazą\n10:05 ERROR Brak połączenia z bazą\n10:06 INFO Licznik ERROR został wyzerowany\nniepelny\n10:07 error male litery\n'
        p,f=self.run_script(12,files={'app.log':log}); want='3 x Brak połączenia z bazą\n1 x Brak miejsca na dysku\n'
        self.assertEqual(p.stdout,want); self.assertEqual(f['raport.txt'],want)
        for value in ['', '10:06 INFO ERROR w tresci\n']:
            p,f=self.run_script(12,files={'app.log':value,'raport.txt':'STARY RAPORT'}); self.assertEqual(f['raport.txt'],'Brak błędów ERROR.\n')
        p,f=self.run_script(12); self.assertEqual(p.stdout,'Brak pliku app.log.\n'); self.assertNotIn('raport.txt',f)

    def test_13_progi_procentowe_i_bezwzgledne(self):
        p,_=self.run_script(13,['basic','300']); self.assertIn('Średnia poprzednio: 300 ms',p.stdout); self.assertIn('Średnia teraz: 300 ms',p.stdout); self.assertIn('Do sprawdzenia: platnosc',p.stdout)
        p,_=self.run_script(13,['basic','240']); self.assertIn('Brak istotnych spowolnień.',p.stdout)
        p,_=self.run_script(13,['basic','241']); self.assertIn('20.5%',p.stdout); self.assertIn('Do sprawdzenia: platnosc',p.stdout)
        p,_=self.run_script(13,['extended','300']); self.assertEqual(p.stdout.splitlines()[-1],'Do sprawdzenia: platnosc')
        p,_=self.run_script(13,['extended','250']); self.assertIn('Brak istotnych spowolnień.',p.stdout)

    def test_14_json_false_zero_null_i_kolejnosc(self):
        files={'przed.json':'{"trybDemo":true,"limitKoszyka":10,"waluta":"PLN","licznik":0,"x":null}', 'po.json':'{"trybDemo":false,"limitKoszyka":20,"jezyk":"pl","x":null}'}
        p,_=self.run_script(14,files=files)
        self.assertEqual(p.stdout,'DODANO jezyk: pl\nUSUNIĘTO licznik: 0\nZMIENIONO limitKoszyka: 10 -> 20\nZMIENIONO trybDemo: true -> false\nUSUNIĘTO waluta: PLN\n')
        p,_=self.run_script(14,files={'przed.json':'{"a":false,"b":0}', 'po.json':'{"b":0,"a":false}'})
        self.assertEqual(p.stdout,'Konfiguracje są identyczne.\n')
        p,_=self.run_script(14); self.assertIn('Brak pliku: przed.json',p.stdout)

    def test_15_wydanie_perf_wersja_plik_i_przypadki_puste(self):
        notes='feat: funkcja A\nfix: poprawka\ndocs: instrukcja\nfeat: funkcja B\nperf: szybciej\n'
        p,f=self.run_script(15,['1.2.0','inne.txt'],files={'inne.txt':notes,'opis-wydania.txt':'stary'})
        want='Wersja 1.2.0\n\nNowe możliwości\n- funkcja A\n- funkcja B\n\nPoprawki\n- poprawka\n\nSzybsze działanie\n- szybciej\n'
        self.assertEqual(f['opis-wydania.txt'],want); self.assertEqual(p.stdout,want)
        for notes,want in [('fix: poprawny rabat','Wersja 1.0.0\n\nPoprawki\n- poprawny rabat\n'),('docs: instrukcja','Wersja 1.0.0\n\nBrak zmian dla użytkownika.\n'),('','Wersja 1.0.0\n\nBrak zmian dla użytkownika.\n')]:
            p,f=self.run_script(15,files={'zmiany.txt':notes}); self.assertEqual(p.stdout,want); self.assertEqual(f['opis-wydania.txt'],want)
        p,f=self.run_script(15); self.assertIn('Brak pliku zmiany.txt.',p.stdout); self.assertNotIn('opis-wydania.txt',f)

if __name__=='__main__': unittest.main(verbosity=2)
