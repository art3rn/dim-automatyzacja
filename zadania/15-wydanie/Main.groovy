def sciezka = args.length >= 2 ? args[1] : 'zmiany.txt'
def plik = new File(sciezka)
if (!plik.isFile()) {
    println "Brak pliku $sciezka. Sprawdź katalog roboczy skryptu."
    return
}
def wersja = args ? args[0] : '1.0.0'
def zmiany = plik.readLines('UTF-8').collect { it.trim() }.findAll { it }
def kategorie = [feat: 'Nowe możliwości', fix: 'Poprawki', perf: 'Szybsze działanie']
def sekcje = []
kategorie.each { prefiks, tytul ->
    def wpisy = zmiany.findAll { it.startsWith("$prefiks: ") }
        .collect { '- ' + it.substring(prefiks.length() + 2) }
    if (wpisy) sekcje << "$tytul\n${wpisy.join('\n')}"
}
def tresc = sekcje ? sekcje.join('\n\n') : 'Brak zmian dla użytkownika.'
def opis = "Wersja $wersja\n\n$tresc\n"
new File('opis-wydania.txt').setText(opis, 'UTF-8')
print opis
