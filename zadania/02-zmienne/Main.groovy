def liczba = 1
def fLiczba = 7.1
def dLiczba = 5.2
def bZmienna = true
def tekst = 'Jakiś tekst'
def tekstO = new String('Inny tekst')
println "liczba: $liczba"
println "fLiczba: $fLiczba"
println "dLiczba: $dLiczba"
println "Tu mamy $tekst, a tu jest $tekstO"
println bZmienna
args.each { println it }
