# Automatyzacja — plan wykonania

**Cel:** wykonać zadania 2–15 z sekcji Automatyzacja i opublikować wszystkie rozwiązania w nowym publicznym repozytorium `dim-automatyzacja`. Część zadania 1 wymagająca prywatnego repozytorium i SSH została pominięta na wyraźne polecenie użytkownika.

**Specyfikacja:** polecenia z https://porzuczek.pl/board/26DIMN5205/4hbgjqnad4fcnd, sekcja Automatyzacja. Lokalna kopia robocza poleceń: `../instrukcje.json`.

**Technologie:** Groovy 5.0.3, istniejący JDK 25 i IntelliJ IDEA. Każde zadanie ma własny katalog `zadania/NN-nazwa/Main.groovy` oraz dane przykładowe. Bez zmieniania istniejących repozytoriów i wcześniejszych zadań Jenkins.

## Kroki

- [ ] Skonfigurować lokalny runtime, nowe publiczne repozytorium i możliwość publikacji.
- [ ] Napisać testy zachowania, uruchomić je przed implementacją i potwierdzić brak implementacji.
- [ ] Zadania 2–9: zmienne; pętla for i join; średnia z walidacją; silnia bez przepełnienia; odczyt/dopisanie pliku; katalogi; sort/unique wejścia z konsoli/pliku; szereg harmoniczny.
- [ ] Zadania 10–11: lodówka zastępowana argumentami, trzy komunikaty o brakach; domknięcia promocji i kolejność, próg, kupon ograniczony do zera.
- [ ] Zadania 12–15: grupowanie dokładnego poziomu ERROR; progi czasów 20% i 50 ms; porównywanie JSON przez containsKey; opis wydania z opcjonalnym plikiem i kategorią perf.
- [ ] Uruchomić wszystkie przykłady i wymagane warianty, zachować wyniki oraz wygenerowane pliki. Testy plikowe działają w osobnych katalogach tymczasowych.
- [ ] Przygotować konfiguracje IntelliJ i instrukcję, sprawdzić uruchomienie skryptu w IDE.
- [ ] Opublikować kod, dane, wyniki i instrukcje w nowym repozytorium. Odczytać opublikowany kod i zweryfikować go w czystej kopii.
- [ ] Wykonać końcowy przegląd i sprawdzić paczkę wyników.

## Weryfikacja brzegów

- Błędne/brakujące argumenty, zero i ujemne liczby; silnia 21 nie może przepełniać int/long.
- Dopisywanie zachowuje dotychczasowe dane, ścieżka do pliku nie jest katalogiem, brak plików nie generuje fałszywych raportów.
- ERROR w treści INFO nie zwiększa liczników; kolejność grup wynika z pierwszego wystąpienia.
- Granice 20%, 20.5%, 50 ms oraz false/0/null jako obecne klucze JSON.
- Pusty plik, same docs, tylko fix, kategoria perf i alternatywna ścieżka notatek dają właściwą konsolę i plik UTF-8.
