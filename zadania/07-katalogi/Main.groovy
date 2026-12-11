boolean createDirectory(String dirPath) {
    def directory = new File(dirPath)
    if (directory.exists()) {
        if (!directory.isDirectory()) {
            println 'Podana ścieżka nie jest katalogiem.'
            return false
        }
        println 'Katalog już istnieje.'
        return true
    }
    if (directory.mkdirs()) {
        println "Katalog został utworzony: $dirPath"
        return true
    }
    println 'Nie udało się utworzyć katalogu.'
    return false
}
boolean listFilesAndDirectories(String dirPath) {
    def directory = new File(dirPath)
    if (!directory.isDirectory()) {
        println 'Podany katalog nie istnieje lub ścieżka nie jest katalogiem.'
        return false
    }
    println "Zawartość katalogu $dirPath:"
    def pliki = []
    directory.eachFile { pliki << it }
    pliki.sort { it.name }.each { file ->
        println "- ${file.name}" + (file.isDirectory() ? ' (Katalog)' : ' (Plik)')
    }
    return true
}
def tryb = args ? args[0] : 'both'
def sciezka = args.length > 1 ? args[1] : 'nowy-katalog'
if (!(tryb in ['create', 'list', 'both'])) {
    println 'Użycie: Main.groovy create|list|both [katalog]'
    System.exit(1)
}
if (tryb in ['create', 'both'] && !createDirectory(sciezka)) System.exit(1)
if (tryb in ['list', 'both'] && !listFilesAndDirectories(sciezka)) System.exit(1)
