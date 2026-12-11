def plik = new File('app.log')
if (!plik.isFile()) {
    println 'Brak pliku app.log.'
    return
}
def logi = plik.getText('UTF-8')
def wiersze = logi.readLines().collect { it.trim().split(/\s+/, 3) }
def bledy = wiersze.findAll { it.size() == 3 && it[1] == 'ERROR' }.collect { it[2] }
def grupy = bledy.groupBy { it }
def raport = grupy.collect { komunikat, wystapienia -> "${wystapienia.size()} x $komunikat" }.join('\n')
def wynik = (raport ?: 'Brak błędów ERROR.') + '\n'
new File('raport.txt').setText(wynik, 'UTF-8')
print wynik
