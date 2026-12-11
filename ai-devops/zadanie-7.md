# Zadanie 7: Wygenerowanie prostego skryptu Bash

Asystent: ChatGPT Codex. Poniżej zapis promptów z ćwiczenia i przygotowanych odpowiedzi.

## Wejście / prompty

```text
Napisz prosty skrypt bash, który sprawdza, czy usługa Docker działa, a jeśli nie - próbuje ją uruchomić.
```

```text
Wyjaśnij działanie tego skryptu linia po linii, tak jakbyś tłumaczył osobie początkującej.
```

## Odpowiedź i rezultat

Skrypt: [check_docker.sh](check_docker.sh). Sprawdza daemon, a nie sam fakt zainstalowania klienta. Na macOS używa Docker Desktop, na Linuksie systemd. W razie problemu kończy się kodem błędu zamiast twierdzić, że Docker działa.

Uruchomienie: `bash check_docker.sh`. Skrypt może uruchomić lokalną usługę Docker. Brak uprawnień do socketu lub błędny kontekst też mogą powodować błąd `docker info` — wtedy należy zbadać diagnostykę, a nie luzować prawa do socketu.

| Linia | Kod | Wyjaśnienie |
|---|---|---|
| 1 | `#!/usr/bin/env bash` | Wybiera Bash przez env. |
| 2 | `set -euo pipefail` | Przerywa po nieobsłużonym błędzie, niezdefiniowanej zmiennej lub błędzie elementu potoku. |
| 3 | `if ! command -v docker >/dev/null 2>&1; then` | Sprawdza dostępność klienta Docker w PATH. |
| 4 | `  echo "Brak polecenia docker. Zainstaluj Docker Desktop lub Docker Engine." >&2` | Wyświetla informację lub komunikat błędu; >&2 kieruje go na stderr, exit kończy program. |
| 5 | `  exit 127` | Zwraca kod braku wymaganej komendy. |
| 6 | `fi` | Zamyka odpowiednio warunek, wybór systemu lub pętlę. |
| 7 | `if docker info >/dev/null 2>&1; then` | Sprawdza kontakt z daemonem, ukrywając diagnostykę w tej próbie. |
| 8 | `  echo "Docker działa."` | Wyświetla informację lub komunikat błędu; >&2 kieruje go na stderr, exit kończy program. |
| 9 | `  exit 0` | Kończy działanie sukcesem. |
| 10 | `fi` | Zamyka odpowiednio warunek, wybór systemu lub pętlę. |
| 11 | `case "$(uname -s)" in` | Wybiera wariant na podstawie nazwy systemu z uname. |
| 12 | `  Darwin) open -a Docker ;;` | Na macOS uruchamia aplikację Docker Desktop. |
| 13 | `  Linux)` | Rozpoczyna wariant dla Linuksa. |
| 14 | `    if command -v systemctl >/dev/null 2>&1; then` | Sprawdza dostępność zarządzania usługami przez systemd. |
| 15 | `      if [ "$(id -u)" -eq 0 ]; then systemctl start docker; else sudo systemctl start docker; fi` | Uruchamia usługę jako root albo przez sudo; sudo może poprosić użytkownika o hasło. |
| 16 | `    else` | Wybiera wariant, gdy warunek nie jest spełniony. |
| 17 | `      echo "Brak systemd. Uruchom Docker zgodnie z konfiguracją systemu." >&2; exit 1` | Wyświetla informację lub komunikat błędu; >&2 kieruje go na stderr, exit kończy program. |
| 18 | `    fi ;;` | Kończy gałąź lub wykonuje jej wskazaną instrukcję sterującą. |
| 19 | `  *) echo "Nieobsługiwany system. Uruchom Docker ręcznie." >&2; exit 1 ;;` | Wyświetla informację lub komunikat błędu; >&2 kieruje go na stderr, exit kończy program. |
| 20 | `esac` | Zamyka odpowiednio warunek, wybór systemu lub pętlę. |
| 21 | `for attempt in {1..30}; do` | Przewiduje maksymalnie 30 kolejnych prób gotowości. |
| 22 | `  if docker info >/dev/null 2>&1; then echo "Docker uruchomiony."; exit 0; fi` | Sprawdza kontakt z daemonem, ukrywając diagnostykę w tej próbie. |
| 23 | `  sleep 2` | Czeka 2 sekundy pomiędzy próbami uruchomienia. |
| 24 | `done` | Zamyka odpowiednio warunek, wybór systemu lub pętlę. |
| 25 | `echo "Docker nie odpowiada po 60 sekundach. Sprawdź logi, kontekst i uprawnienia." >&2` | Wyświetla informację lub komunikat błędu; >&2 kieruje go na stderr, exit kończy program. |
| 26 | `exit 1` | Kończy działanie błędem. |
