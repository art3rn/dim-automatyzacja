#!/bin/sh
set -eu
root=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
numer=${1:-}
if [ "$#" -gt 0 ]; then shift; fi
case "$numer" in
  2|02) katalog=02-zmienne ;;
  3|03) katalog=03-petle ;;
  4|04) katalog=04-srednia ;;
  5|05) katalog=05-silnia ;;
  6|06) katalog=06-pliki ;;
  7|07) katalog=07-katalogi ;;
  8|08) katalog=08-dane ;;
  9|09) katalog=09-szereg ;;
  10) katalog=10-lodowka ;;
  11) katalog=11-promocje ;;
  12) katalog=12-logi ;;
  13) katalog=13-czasy ;;
  14) katalog=14-konfiguracje ;;
  15) katalog=15-wydanie ;;
  *) echo 'Użycie: sh uruchom.sh NUMER_2_15 [argumenty skryptu]'; exit 1 ;;
esac
if [ -n "${GROOVY_HOME:-}" ]; then
  groovy_cmd="$GROOVY_HOME/bin/groovy"
elif [ -x "$root/.runtime/groovy-5.0.3/bin/groovy" ]; then
  groovy_cmd="$root/.runtime/groovy-5.0.3/bin/groovy"
elif command -v groovy >/dev/null 2>&1; then
  groovy_cmd=groovy
else
  echo 'Najpierw wykonaj sh setup.sh lub ustaw GROOVY_HOME.'
  exit 1
fi
cd "$root/zadania/$katalog"
exec "$groovy_cmd" Main.groovy "$@"
