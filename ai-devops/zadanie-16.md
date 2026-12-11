# Zadanie 16: Konwersja Bash do PowerShell

Asystent: ChatGPT Codex. Poniżej zapis promptów z ćwiczenia i przygotowanych odpowiedzi.

## Wejście / prompty

```text
#!/bin/bash
# Prosty skrypt do backupu bazy danych

DB_NAME="app_database"
BACKUP_DIR="/var/backups/db"
DATE=$(date +%Y%m%d_%H%M%S)
FILENAME="${BACKUP_DIR}/${DB_NAME}_${DATE}.sql.gz"

# Sprawdź czy katalog istnieje
if [ ! -d "$BACKUP_DIR" ]; then
  mkdir -p "$BACKUP_DIR"
  echo "Utworzono katalog $BACKUP_DIR"
fi

# Wykonaj backup
echo "Rozpoczynam backup bazy $DB_NAME..."
mysqldump -u root -p "$DB_NAME" | gzip > "$FILENAME"

if [ $? -eq 0 ]; then
  echo "Backup zakończony sukcesem: $FILENAME"
else
  echo "Błąd podczas wykonywania backupu!"
  exit 1
fi
```

```text
Przekonwertuj ten skrypt bash na równoważny skrypt PowerShell dla Windows.
```

## Odpowiedź i rezultat

Oryginał zadania zachowano w [backup-db.sh](backup-db.sh). Odpowiednik dla **PowerShell 7+**, działający też na Windows, znajduje się w [backup-db.ps1](backup-db.ps1).

```powershell
pwsh -NoProfile -File ./backup-db.ps1 -Database app_database -BackupDir ./backups -User root
```

Wymagany jest klient MySQL `mysqldump` w PATH i uprawnienie do odczytu bazy. `-p` prosi interaktywnie o hasło; nie zapisuj hasła w kodzie ani argumentach. Domyślny katalog to lokalne backups zamiast /var/backups/db. PowerShell używa `$zmiennych`, `Get-Date`, `Join-Path` i wyjątków .NET. Nie potrzebuje zewnętrznego gzip: kompresuje surowy strumień stdout przez GZipStream, co zachowuje bajty SQL. Argumenty procesu przekazuje przez ArgumentList, bez konkatenowania poleceń powłoki.

Oryginał sprawdza `$?` całego potoku, które w Bash bez pipefail zwykle opisuje gzip — może przeoczyć błąd mysqldump. Konwersja jawnie sprawdza ExitCode procesu, kończy błąd kodem 1 i usuwa wyłącznie własny częściowy plik. Unikalna nazwa i CreateNew chronią wcześniejsze backupy. Poprawny gzip nie dowodzi odtwarzalności bazy; w praktyce potrzebna jest próba restore.

Weryfikacja: przenośny PowerShell 7.7.1 na macOS, kontrolowany eksport SQL zamiast rzeczywistej bazy; sprawdzono sukces i błąd. Oryginału Bash nie uruchamiano na /var/backups. Uruchomienie na docelowym Windows i rzeczywistym MySQL pozostaje testem środowiska docelowego.

Dodatkowy test regresji: po Set-Location względny katalog backups jest przekształcany na DirectoryInfo.FullName. Dzięki temu operacje PowerShell i .NET zapisują i usuwają ten sam plik. Test przeszedł po poprawce.
