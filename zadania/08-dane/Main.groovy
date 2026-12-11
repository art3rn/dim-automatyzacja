def processData(String data, String operation) {
    def items = data.split(',').collect { it.trim() }.findAll { it }
    switch (operation) {
        case 'sort': return items.sort()
        case 'unique': return items.unique()
        default: throw new IllegalArgumentException("Nieznana operacja: $operation")
    }
}
def operation = args ? args[0] : 'sort'
println 'Wprowadź dane (oddzielone przecinkami) lub ścieżkę do pliku:'
def input = args.length > 1 ? args[1] : new BufferedReader(new InputStreamReader(System.in, 'UTF-8')).readLine()
if (input == null) {
    println 'Brak danych wejściowych.'
    System.exit(1)
}
def file = new File(input)
if (args.length > 1 && !file.exists()) {
    println "Plik nie istnieje: $input"
    System.exit(1)
}
if (file.isDirectory()) {
    println 'Podana ścieżka jest katalogiem.'
    System.exit(1)
}
def data = file.isFile() ? file.getText('UTF-8') : input
try {
    println "Przetworzone dane: ${processData(data, operation)}"
} catch (IllegalArgumentException e) {
    println e.message
    System.exit(1)
}
