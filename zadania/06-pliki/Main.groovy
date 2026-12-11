def tryb = args ? args[0] : 'both'
if (!(tryb in ['read', 'append', 'both'])) {
    println 'Użycie: Main.groovy read|append|both [plik] [tekst]'
    System.exit(1)
}
def file = new File(args.length > 1 ? args[1] : 'example.txt')
if (file.isDirectory()) {
    println 'Podana ścieżka jest katalogiem, a nie plikiem.'
    System.exit(1)
}
if (tryb in ['read', 'both']) {
    if (file.exists()) {
        println 'Zawartość pliku:'
        println file.getText('UTF-8')
    } else {
        println 'Plik nie istnieje.'
        if (tryb == 'read') System.exit(1)
    }
}
if (tryb in ['append', 'both']) {
    def tekst = args.length > 2 ? args[2] : 'Dodatkowa linia tekstu.'
    if (file.exists() && file.length() > 0 && !file.getText('UTF-8').endsWith('\n')) {
        file.append('\n', 'UTF-8')
    }
    file.append(tekst + (tekst.endsWith('\n') ? '' : '\n'), 'UTF-8')
    println "Nowa zawartość została dodana: ${file.name}"
}
