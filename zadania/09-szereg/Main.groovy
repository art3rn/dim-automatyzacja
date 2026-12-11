double sumaSzereguHarmonicznego(int n) {
    if (n <= 0) throw new IllegalArgumentException('Podaj dodatnią liczbę całkowitą.')
    double suma = 0.0
    for (int i = 1; i <= n; i++) suma += 1.0d / i
    return suma
}
if (!args) {
    println 'Podaj przynajmniej jedną liczbę jako argument.'
    System.exit(1)
}
def bledy = false
args.each { arg ->
    try {
        int liczba = arg.toInteger()
        println "Suma $liczba początkowych wyrazów szeregu harmonicznego to: ${sumaSzereguHarmonicznego(liczba)}"
    } catch (IllegalArgumentException ignored) {
        println "Argument '$arg' nie jest prawidłową dodatnią liczbą całkowitą."
        bledy = true
    }
}
if (bledy) System.exit(1)
