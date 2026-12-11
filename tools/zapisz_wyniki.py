#!/usr/bin/env python3
"""Uruchamia przykłady w katalogach tymczasowych i zachowuje ich prawdziwe wyniki."""
import importlib.util
import json
from pathlib import Path
import sys

ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('test_zadania',ROOT/'tests/test_zadania.py')
tests=importlib.util.module_from_spec(spec); spec.loader.exec_module(tests)
runner=tests.Zadania()
base_logs=(ROOT/'zadania/12-logi/app.log').read_text(encoding='utf-8')
przed=(ROOT/'zadania/14-konfiguracje/przed.json').read_text(encoding='utf-8')
po=(ROOT/'zadania/14-konfiguracje/po.json').read_text(encoding='utf-8')
notes=(ROOT/'zadania/15-wydanie/zmiany.txt').read_text(encoding='utf-8')
cases=[
 (2,'zmienne',['Ala','Nowak'],'',{}),
 (3,'petle',['3','-1','10'],'',{}), (3,'join',['--join','3','-1','10'],'',{}), (3,'puste',[],'',{}),
 (4,'srednia',['2','3'],'',{}), (4,'bledne-dane',['abc','3'],'',{}),
 (5,'silnia',['0','5','21'],'',{}), (5,'bledne-dane',['-1','abc','3'],'',{}),
 (6,'odczyt-i-dopisanie',['both','example.txt','Nowa linia'],'',{'example.txt':'Pierwsza linia\n'}),
 (6,'nowy-plik',['append','nowy.txt','Zażółć gęślą jaźń'],'',{}),
 (7,'nowy-katalog',['both','nowy/podkatalog'],'',{}),
 (7,'listowanie',['list','.'],'',{'a.txt':'a','pod/b.txt':'b'}),
 (8,'sort-konsola',['sort'],'gruszka, jablko, banan\n',{}),
 (8,'unique-plik',['unique','dane.txt'],'',{'dane.txt':'a, b, a, b, c'}),
 (8,'brak-pliku',['sort','brakujacy.txt'],'',{}),
 (9,'szereg',['1','2','3','10'],'',{}),
 (10,'domyslna-lodowka',[],'',{}),
 (10,'dodany-chleb',['jajka','mleko','maka','ser','chleb'],'',{}),
 (10,'wlasna-lodowka',['jajka','ser','chleb'],'',{}),
 (11,'promocje',[],'',{}),
 (12,'poczatkowe-logi',[],'',{'app.log':base_logs}),
 (12,'pulapka-info',[],'',{'app.log':base_logs+'10:05 ERROR Brak połączenia z bazą\n10:06 INFO Licznik ERROR został wyzerowany\n'}),
 (12,'bez-error',[],'',{'app.log':'10:06 INFO Licznik ERROR został wyzerowany\n'}),
 (12,'pusty-plik',[],'',{'app.log':''}), (12,'brak-pliku',[],'',{}),
 (13,'podstawowe',['basic','300'],'',{}), (13,'granica-20-procent',['basic','240'],'',{}),
 (13,'wzrost-20-5-procent',['basic','241'],'',{}), (13,'rozszerzenie-status',['extended','300'],'',{}),
 (13,'granica-50-ms',['extended','250'],'',{}),
 (14,'demo', ['--demo'],'',{}),
 (14,'licznik-zero',[],'',{'przed.json':przed,'po.json':po}),
 (14,'usuniety-licznik-zero',[],'',{'przed.json':przed,'po.json':json.dumps({k:v for k,v in json.loads(po).items() if k!='licznik'})}),
 (14,'identyczne-inna-kolejnosc',[],'',{'przed.json':'{"a":false,"b":0}','po.json':'{"b":0,"a":false}'}),
 (14,'brak-pliku',[],'',{}),
 (15,'poczatkowe',[],'',{'zmiany.txt':'\n'.join(notes.splitlines()[:4])+'\n'}),
 (15,'nowa-kategoria-perf',[],'',{'zmiany.txt':notes}),
 (15,'tylko-fix',[],'',{'zmiany.txt':'fix: poprawny rabat\n'}),
 (15,'tylko-docs',[],'',{'zmiany.txt':'docs: instrukcja uruchamiania projektu\n'}),
 (15,'pusty-plik',[],'',{'zmiany.txt':''}),
 (15,'alternatywna-sciezka',['1.2.0','zmiany-wersji-1.2.txt'],'',{'zmiany-wersji-1.2.txt':(ROOT/'zadania/15-wydanie/zmiany-wersji-1.2.txt').read_text(encoding='utf-8')}),
 (15,'brak-pliku',[],'',{})
]
out=ROOT/'wyniki'; out.mkdir(exist_ok=True)
manifest=[]
for nr,name,args,stdin,files in cases:
    process,generated=runner.run_script(nr,args,stdin,files)
    target=out/f'{nr:02d}-{name}.txt'
    target.write_text(process.stdout,encoding='utf-8')
    entry={'zadanie':nr,'wariant':name,'argumenty':args,'stdin':stdin,'kod_wyjscia':process.returncode,'wynik':str(target.relative_to(ROOT)),'pliki_wejsciowe':files}
    outputs={k:v for k,v in generated.items() if k not in files or files[k]!=v}
    if outputs:
        entry['pliki_wynikowe']=outputs
    manifest.append(entry)
(out/'manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(f'Zapisano {len(manifest)} rzeczywistych uruchomień do wyniki/.')
