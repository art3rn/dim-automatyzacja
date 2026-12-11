# Zadanie 8: Analiza krótkiego błędu

Asystent: ChatGPT Codex. Poniżej zapis promptów z ćwiczenia i przygotowanych odpowiedzi.

## Wejście / prompty

```text
ERROR: for app  Cannot start service app: driver failed programming external connectivity on endpoint app (172.18.0.2): Error starting userland proxy: listen tcp4 0.0.0.0:3000: bind: address already in use
```

```text
Co oznacza ten błąd i jak mogę go rozwiązać?
```

## Odpowiedź i rezultat

Kontener próbuje opublikować port TCP 3000 na wszystkich interfejsach hosta, ale port jest już zajęty. To konflikt portu hosta, nie dowód błędu aplikacji wewnątrz kontenera.

1. Na macOS sprawdź `lsof -nP -iTCP:3000 -sTCP:LISTEN` i `docker ps --format 'table {{.Names}}\t{{.Ports}}'`.
2. Jeśli to zbędny kontener, zatrzymaj konkretnie zidentyfikowany kontener przez `docker stop NAZWA`. Nie zabijaj przypadkowych procesów.
3. Jeśli port powinien pozostać zajęty, zmień mapowanie Compose na `"127.0.0.1:3001:3000"`. Aplikacja nadal słucha na 3000 wewnątrz kontenera; klient łączy się z localhost:3001.
4. Po zmianie odtwórz tylko usługę aplikacji, np. `docker compose up -d app`, i sprawdź logi/healthcheck.

W ćwiczeniu nie zatrzymywano żadnych istniejących usług użytkownika.
