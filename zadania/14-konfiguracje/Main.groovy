import groovy.json.JsonSlurper

def parser = new JsonSlurper()
def przed
def po
if (args && args[0] == '--demo') {
    przed = parser.parseText('{"trybDemo":true,"limitKoszyka":10,"waluta":"PLN"}')
    po = parser.parseText('{"trybDemo":false,"limitKoszyka":20,"jezyk":"pl"}')
} else {
    for (nazwa in ['przed.json', 'po.json']) {
        if (!new File(nazwa).isFile()) {
            println "Brak pliku: $nazwa"
            return
        }
    }
    przed = parser.parse(new File('przed.json'), 'UTF-8')
    po = parser.parse(new File('po.json'), 'UTF-8')
}
def klucze = (przed.keySet().toList() + po.keySet().toList()).unique().sort()
def zmiany = []
klucze.each { klucz ->
    if (!przed.containsKey(klucz)) zmiany << "DODANO $klucz: ${po[klucz]}"
    else if (!po.containsKey(klucz)) zmiany << "USUNIĘTO $klucz: ${przed[klucz]}"
    else if (przed[klucz] != po[klucz]) zmiany << "ZMIENIONO $klucz: ${przed[klucz]} -> ${po[klucz]}"
}
println zmiany ? zmiany.join('\n') : 'Konfiguracje są identyczne.'
