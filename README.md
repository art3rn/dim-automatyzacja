# Automatyzacja i AI DevOps

- **[AI DevOps — zadania 01–31](ai-devops/README.md)**: odpowiedzi, skrypty, diagramy, szablony i wyniki testów. Zadanie 31 jest przygotowaną wiadomością, bez wysyłania.
- **Automatyzacja — zadania 2–15**: poniższa instrukcja oraz folder zadania/.

---

# Automatyzacja — Groovy

Rozwiązania z sekcji **Automatyzacja** kursu [DevOps i mikrousługi](https://porzuczek.pl/board/26DIMN5205/4hbgjqnad4fcnd).

Zadanie 1 dotyczące prywatnego repozytorium i SSH pominięto na polecenie użytkownika. Pozostałe zadania (2–15), rozszerzenia, przykładowe dane, wyniki i testy znajdują się w tym nowym publicznym repozytorium. Dotychczasowych repozytoriów nie zmieniano.

## Szybkie uruchomienie

Wymagania: JDK 11 lub nowszy, Python 3, curl i dostęp do Maven Central przy pierwszym pobraniu Groovy. Sprawdzono na macOS, JDK 25.0.5.1 i Groovy 5.0.3. Dystrybucja jest pobierana z Maven Central i weryfikowana SHA-512.

```sh
sh setup.sh
sh uruchom.sh 2 Ala Nowak
sh uruchom.sh 4 2 3
sh uruchom.sh 5 0 5 21
sh uruchom.sh 10 jajka ser chleb
sh uruchom.sh 12
sh uruchom.sh 15 1.2.0 zmiany-wersji-1.2.txt
```

Jeżeli masz kilka JDK, ustaw `JAVA_HOME` na katalog wybranego JDK. Możesz też wskazać istniejącą instalację przez `GROOVY_HOME`. Launcher uruchamia skrypt w jego własnym katalogu, dlatego pliki wejściowe i wynikowe mają przewidywalną lokalizację. W zadaniach 6, 12 i 15 uruchomienie modyfikuje odpowiednio wybrany plik, `raport.txt` lub `opis-wydania.txt`.

## Zadania i przykłady

| Nr | Katalog | Przykład argumentów po numerze zadania |
|---|---|---|
| 1 | `zadania/01-integracja` | Pominięte: prywatne repozytorium i SSH |
| 2 | `zadania/02-zmienne` | `Ala Nowak` |
| 3 | `zadania/03-petle` | `3 -1 10` — for; `--join 3 -1 10` — alternatywny zapis; każdy wariant daje jeden wiersz |
| 4 | `zadania/04-srednia` | `2 3` → 2.5; błędne dane kończą proces kodem 1 |
| 5 | `zadania/05-silnia` | `0 5 21` — BigInteger, bez przepełnienia long |
| 6 | `zadania/06-pliki` | `both example.txt "Nowa linia"`; również `read` i `append` |
| 7 | `zadania/07-katalogi` | `both nowy-katalog`; również `create` i `list` |
| 8 | `zadania/08-dane` | `sort dane.txt` albo `unique dane.txt`; bez pliku czyta konsolę |
| 9 | `zadania/09-szereg` | `1 2 3 10` — dodatnie liczby całkowite |
| 10 | `zadania/10-lodowka` | bez argumentów lub `jajka ser chleb`; argumenty zastępują lodówkę |
| 11 | `zadania/11-promocje` | bez argumentów — wszystkie warianty, próg i zabezpieczenie kuponu |
| 12 | `zadania/12-logi` | bez argumentów — czyta `app.log`, zapisuje `raport.txt` |
| 13 | `zadania/13-czasy` | `basic 240`, `basic 241`, `extended 300`, `extended 250` |
| 14 | `zadania/14-konfiguracje` | bez argumentów — pliki JSON; `--demo` — początkowe JSON-y z kodu |
| 15 | `zadania/15-wydanie` | `1.2.0 zmiany-wersji-1.2.txt` — wersja i opcjonalny plik |

W zadaniu 8 sortowanie jest tekstowe, tak jak w podanym przykładzie `items.sort()`; usuwa otaczające spacje. `unique` zachowuje kolejność pierwszego wystąpienia. Drugi argument skryptu wskazuje plik; jego brak jest zgłaszany jako błąd. Wejście z konsoli może być tekstem albo ścieżką do istniejącego pliku. W zadaniu 13 tryb `basic` pokazuje początkowe średnie 300 ms i warunek >20%; tryb `extended` dodaje status oraz wymaga jednocześnie >20% i >50 ms. Progi są ścisłe i sprawdzane przed zaokrąglaniem. Zadanie 11 pokazuje pierwotny kupon -5 osobno, natomiast domknięcie `kupon` w końcowych obliczeniach ogranicza cenę do zera.

### Dlaczego containsKey w zadaniu 14?

W Groovy `false`, `0` i `null` dają fałsz w warunku. Dlatego `if (!po[klucz])` nie odróżnia istniejącego, wyłączonego ustawienia od brakującego klucza. `po.containsKey(klucz)` sprawdza obecność niezależnie od wartości. Porównanie pomija kolejność kluczy, ale zachowuje ich alfabetyczną kolejność w raporcie.

## IntelliJ IDEA

Każdy folder `zadania/NN-nazwa` zawiera samodzielny `Main.groovy`. Po `sh setup.sh` wykonaj `python3 tools/przygotuj_intellij.py`, aby utworzyć lokalne konfiguracje IDE dla poszczególnych zadań i projektu zbiorczego. Wygenerowane konfiguracje używają JDK o nazwie `25`; jeśli masz inny JDK, wybierz go w Project Structure. Otwórz główny folder repozytorium lub folder wybranego zadania. Z listy konfiguracji wybierz **Zadanie N** i uruchom zieloną strzałką.

Ręczna konfiguracja: wybierz JDK i dodaj bibliotekę Groovy z `.runtime/groovy-5.0.3/lib` (Project Structure → Libraries → Java; zaznacz JAR-y). W konfiguracji **Groovy** wskaż `Main.groovy`, a **Working directory** ustaw na folder tego zadania. Argumenty wpisz w **Program arguments**. Przygotowana lokalna paczka ma konfiguracje IDE i Groovy SDK; pliki `.idea` i `.iml` są pomijane przez Git.

## Testy i zachowane wyniki

```sh
GROOVY="$PWD/.runtime/groovy-5.0.3/bin/groovy" python3 tests/test_zadania.py
```

Testy uruchamiają prawdziwe skrypty w katalogach tymczasowych. Sprawdzają wynik, status procesu i zawartość plików, w tym brak pliku, pustą listę i UTF-8. Nie zmieniają danych przykładowych z repozytorium. W `wyniki/` są rzeczywiste wyniki uruchomień i próby z poleceń, a `wyniki/manifest.json` opisuje ich parametry. Każde zadanie ma własny plik źródłowy, więc klasy skryptowe Main nie są łączone w jedną klasę.

## Źródła

- [Apache Groovy 5 — opis wydania i zgodność z JDK](https://www.groovy-lang.org/releasenotes/groovy-5.0.html)
- [Instalacja Groovy](https://www.groovy-lang.org/install.html)
- [Projekt startowy wskazany w zadaniu 7](https://drive.google.com/file/d/1RrZ6te_L1Ktx8PJPLapwrxTRQrAj9vPL/view) — funkcje createDirectory i listFilesAndDirectories rozwinięto zgodnie z kodem zamieszczonym bezpośrednio w poleceniu; pobieranie archiwum Drive nie powiodło się.
