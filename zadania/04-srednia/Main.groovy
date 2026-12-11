if (args.length != 2) {
    println 'Podaj dokładnie dwie liczby jako argumenty.'
    System.exit(1)
}
try {
    double liczba1 = args[0].toDouble()
    double liczba2 = args[1].toDouble()
    if (!Double.isFinite(liczba1) || !Double.isFinite(liczba2)) {
        throw new NumberFormatException()
    }
    double srednia = liczba1 / 2 + liczba2 / 2
    println "Średnia podanych liczb to: $srednia"
} catch (NumberFormatException ignored) {
    println 'Podano nieprawidłowe dane. Upewnij się, że oba argumenty są liczbami.'
    System.exit(1)
}
