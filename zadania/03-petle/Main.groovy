if (args && args[0] == '--join') {
    println args.drop(1).join(', ')
    return
}
def wynik = ''
for (int i = 0; i < args.length; i++) {
    wynik += (i > 0 ? ', ' : '') + args[i]
}
println wynik
