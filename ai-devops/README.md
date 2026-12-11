# AI DevOps — zadania 01–31

Rozwiązania z sekcji [AI DevOps](https://porzuczek.pl/board/26DIMN5205/4hbgjqnad4fcnd). Na polecenie użytkownika wszystkie materiały są w tym samym publicznym repozytorium co Automatyzacja. Poprzednie ćwiczenia w zadania/ pozostają zachowane.

Wykorzystano ChatGPT Codex, dopuszczony w poleceniach jako alternatywa dla Cursora. W zadaniu 2 rzeczywiście uruchomiono dwa różne modele w oddzielnych kontekstach. Zadanie 00 dostosowano do wspólnego repozytorium i dostępnego asystenta. **Zadanie 31 to tylko treść wiadomości na Teams; niczego nie wysłano**, zgodnie z decyzją użytkownika.

## Indeks

| Nr | Rozwiązanie | Rezultat |
|---|---|---|
| 00 | [Przygotowanie repozytorium i instalacja Cursor](zadanie-0.md) | Dostosowane: wspólne repo i Codex |
| 01 | [Pierwsze kroki z asystentem AI](zadanie-1.md) | Kod / odpowiedzi przygotowane |
| 02 | [Porównanie odpowiedzi różnych modeli](zadanie-2.md) | Kod / odpowiedzi przygotowane |
| 03 | [Podstawowe formatowanie promptu](zadanie-3.md) | Kod / odpowiedzi przygotowane |
| 04 | [Określanie roli w promptach](zadanie-4.md) | Kod / odpowiedzi przygotowane |
| 05 | [Wizualizacja ASCII Art](zadanie-5.md) | Kod / odpowiedzi przygotowane |
| 06 | [Pierwszy diagram Mermaid](zadanie-6.md) | Kod / odpowiedzi przygotowane |
| 07 | [Wygenerowanie prostego skryptu Bash](zadanie-7.md) | Kod / odpowiedzi przygotowane |
| 08 | [Analiza krótkiego błędu](zadanie-8.md) | Kod / odpowiedzi przygotowane |
| 09 | [Weryfikacja prostego YAML](zadanie-9.md) | Kod / odpowiedzi przygotowane |
| 10 | [Generowanie prostego pliku .gitignore](zadanie-10.md) | Kod / odpowiedzi przygotowane |
| 11 | [Generowanie prostego testu jednostkowego](zadanie-11.md) | Kod / odpowiedzi przygotowane |
| 12 | [Optymalizacja prostego skryptu](zadanie-12.md) | Kod / odpowiedzi przygotowane |
| 13 | [Generowanie komentarzy dokumentacyjnych](zadanie-13.md) | Kod / odpowiedzi przygotowane |
| 14 | [Wyjaśnienie fragmentu logów](zadanie-14.md) | Kod / odpowiedzi przygotowane |
| 15 | [Refaktoryzacja prostej funkcji](zadanie-15.md) | Kod / odpowiedzi przygotowane |
| 16 | [Konwersja Bash do PowerShell](zadanie-16.md) | Kod / odpowiedzi przygotowane |
| 17 | [Generowanie kodu na podstawie opisu](zadanie-17.md) | Kod / odpowiedzi przygotowane |
| 18 | [Analiza wymagań bezpieczeństwa](zadanie-18.md) | Kod / odpowiedzi przygotowane |
| 19 | [Generowanie prostej dokumentacji](zadanie-19.md) | Kod / odpowiedzi przygotowane |
| 20 | [Generowanie wyrażeń regularnych](zadanie-20.md) | Kod / odpowiedzi przygotowane |
| 21 | [Transformacja danych](zadanie-21.md) | Kod / odpowiedzi przygotowane |
| 22 | [Generowanie README dla projektu](zadanie-22.md) | Kod / odpowiedzi przygotowane |
| 23 | [Analiza złożoności algorytmu](zadanie-23.md) | Kod / odpowiedzi przygotowane |
| 24 | [Interpretacja danych wydajnościowych](zadanie-24.md) | Kod / odpowiedzi przygotowane |
| 25 | [Generowanie prostego Jenkinsfile](zadanie-25.md) | Kod / odpowiedzi przygotowane |
| 26 | [Analiza i poprawa istniejącego Jenkinsfile](zadanie-26.md) | Kod / odpowiedzi przygotowane |
| 27 | [Generowanie diagramu Mermaid dla potoku Jenkins](zadanie-27.md) | Kod / odpowiedzi przygotowane |
| 28 | [Skrypt do zarządzania zadaniami Jenkins](zadanie-28.md) | Kod / odpowiedzi przygotowane |
| 29 | [Generowanie szablonu konfiguracji Jenkins](zadanie-29.md) | Kod / odpowiedzi przygotowane |
| 30 | [Podsumowanie nauki z AI](zadanie-30.md) | Kod / odpowiedzi przygotowane |
| 31 | [Wysłanie linku do repozytorium](zadanie-31.md) | Przygotowana treść, niewysłana |

## Uruchomienie na tym Macu

Wymagania: Node 22+ (sprawdzono Node 24.18.0), npm, Python 3.9+. Z folderu ai-devops:

```sh
npm ci
npm test
python3 -m unittest discover -s tests -p 'test_*.py' -v
npm test --prefix demo-node
npm run build --prefix demo-node
python3 json-to-csv.py users.json users.csv
```

Test PowerShell jest pomijany, jeżeli pwsh nie jest w PATH; można wskazać go zmienną PWSH. Na tym komputerze wykonano ten test przenośnym PowerShell 7.7.1 pobranym z oficjalnego repo Microsoft i zweryfikowanym SHA256. Testy API tworzą lokalny serwer HTTP na losowym porcie i nie zmieniają rzeczywistego Jenkinsa. Testy skryptu startu Dockera używają kontrolowanych poleceń, więc nie uruchamiają usług systemowych podczas unittest.

Pliki sum.js, config*.js, task-filter.js, ipv4-validator.js i find-pairs*.js eksportują funkcje przez CommonJS. Można je wczytać przez require. backup-db.sh to zachowany oryginał z polecenia, przeznaczony do analizy; nie uruchamiaj go bez ustawienia własnej bazy i katalogu. backup-db.ps1 wymaga PowerShell 7 i mysqldump. check_docker.sh może uruchomić lokalny Docker Desktop/systemd.

## Kontenery i szablony

```sh
# Sprawdzenie Compose bez startowania usług:
POSTGRES_PASSWORD=validation-only docker compose config -q
docker compose -f docker-compose-secure.yml config -q
JENKINS_ADMIN_PASSWORD=validation-only docker compose -f docker-compose-jenkins.yml config -q
# Lokalny obraz aplikacji:
docker build -t dim-ai-devops-demo:local demo-node
```

Placeholdery validation-only służą wyłącznie walidacji składni. Do uruchomienia użyj własnych sekretów poza Git. Pliki Jenkinsfile i Jenkinsfile-fixed wymagają agenta docker-node, Multibranch Pipeline, trwałej zmiennej środowiskowej namespace i credentials opisanego w zadaniach 25–26. Publikowanie obrazu do rejestru nie zostało wykonane. Szablon JCasC z zadania 29 ma osobny Compose/projekt/wolumen i port 8082; nie zastępuje wcześniejszego Jenkinsa.

Diagramy 6 i 27 zweryfikowano w Mermaid Live Editor i zapisano jako źródła .mmd oraz SVG. API docs i README opisujące hipotetyczne aplikacje jawnie oznaczają założenia zamiast udawać działające wdrożenia.

## Dowody weryfikacji

Katalog [wyniki](wyniki/) zawiera rzeczywiste wyjścia testów i kontroli. Testy JavaScript obejmują 10 przypadków, Python 12 metod (w tym PowerShell); demo-node ma jeden test. Wyniki błędnych wejść nie są przedstawiane jako pomyślne wykonanie. Szczegóły infrastruktury i zakres uruchomień opisano w [wyniki/WERYFIKACJA.md](wyniki/WERYFIKACJA.md).
