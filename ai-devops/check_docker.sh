#!/usr/bin/env bash
set -euo pipefail
if ! command -v docker >/dev/null 2>&1; then
  echo "Brak polecenia docker. Zainstaluj Docker Desktop lub Docker Engine." >&2
  exit 127
fi
if docker info >/dev/null 2>&1; then
  echo "Docker działa."
  exit 0
fi
case "$(uname -s)" in
  Darwin) open -a Docker ;;
  Linux)
    if command -v systemctl >/dev/null 2>&1; then
      if [ "$(id -u)" -eq 0 ]; then systemctl start docker; else sudo systemctl start docker; fi
    else
      echo "Brak systemd. Uruchom Docker zgodnie z konfiguracją systemu." >&2; exit 1
    fi ;;
  *) echo "Nieobsługiwany system. Uruchom Docker ręcznie." >&2; exit 1 ;;
esac
for attempt in {1..30}; do
  if docker info >/dev/null 2>&1; then echo "Docker uruchomiony."; exit 0; fi
  sleep 2
done
echo "Docker nie odpowiada po 60 sekundach. Sprawdź logi, kontekst i uprawnienia." >&2
exit 1
