BigInteger silnia(int n) {
    if (n < 0) throw new IllegalArgumentException('Silnia wymaga liczby nieujemnej.')
    BigInteger wynik = BigInteger.ONE
    for (int i = 2; i <= n; i++) wynik *= i
    return wynik
}
if (!args) {
    println 'Podaj przynajmniej jedną liczbę jako argument.'
    System.exit(1)
}
def bledy = false
args.each { arg ->
    try {
        int liczba = arg.toInteger()
        println "Silnia liczby $liczba to: ${silnia(liczba)}"
    } catch (IllegalArgumentException ignored) {
        println "Argument '$arg' nie jest prawidłową nieujemną liczbą całkowitą."
        bledy = true
    }
}
if (bledy) System.exit(1)
