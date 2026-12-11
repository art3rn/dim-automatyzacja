def obliczCene(cena, promocje) {
    def wynik = cena
    promocje.each { promocja -> wynik = promocja(wynik) }
    return wynik
}
def rabatProcentowy = { cena -> cena * 0.8 }
def kuponBezOgraniczenia = { cena -> cena - 10 }
println "Kupon bez ograniczenia dla 5: ${obliczCene(5, [kuponBezOgraniczenia])} zł"
def kupon = { cena -> def wynik = cena - 10; wynik < 0 ? 0 : wynik }
def rabatZaProg = { cena -> cena >= 100 ? cena - 15 : cena }
println "Sam rabat: ${rabatProcentowy(100)} zł"
println "Sam kupon: ${kupon(100)} zł"
println "Najpierw rabat: ${obliczCene(100, [rabatProcentowy, kupon])} zł"
println "Najpierw kupon: ${obliczCene(100, [kupon, rabatProcentowy])} zł"
println "Próg przed rabatem: ${obliczCene(110, [rabatZaProg, rabatProcentowy])} zł"
println "Rabat przed progiem: ${obliczCene(110, [rabatProcentowy, rabatZaProg])} zł"
println "Kupon dla 5: ${obliczCene(5, [kupon])} zł"
println "Kupon dla 10: ${obliczCene(10, [kupon])} zł"
println "Bez promocji: ${obliczCene(100, [])} zł"
