def tryb = args ? args[0] : 'basic'
if (!(tryb in ['basic', 'extended'])) {
    println 'Użycie: Main.groovy basic|extended [nowy_czas_platnosci]'
    System.exit(1)
}
def poprzednio = [katalog: 200, koszyk: 500, platnosc: 200]
def teraz = [katalog: 100, koszyk: 500, platnosc: 300]
try {
    if (args.length > 1) teraz.platnosc = args[1].toBigDecimal()
    if (teraz.platnosc < 0) throw new NumberFormatException()
} catch (NumberFormatException ignored) {
    println 'Czas płatności musi być liczbą nieujemną.'
    System.exit(1)
}
if (tryb == 'extended') {
    poprzednio.status = 10
    teraz.status = 15
}
println "Średnia poprzednio: ${poprzednio.values().sum() / poprzednio.size()} ms"
println "Średnia teraz: ${teraz.values().sum() / teraz.size()} ms"
def doSprawdzenia = []
poprzednio.each { nazwa, czas ->
    def roznica = teraz[nazwa] - czas
    def zmianaProcent = roznica * 100.0 / czas
    println "$nazwa: $czas ms -> ${teraz[nazwa]} ms; zmiana: $zmianaProcent%"
    if (zmianaProcent > 20 && (tryb == 'basic' || roznica > 50)) doSprawdzenia << nazwa
}
println doSprawdzenia ? "Do sprawdzenia: ${doSprawdzenia.join(', ')}" : 'Brak istotnych spowolnień.'
