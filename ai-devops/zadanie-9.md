# Zadanie 9: Weryfikacja prostego YAML

Asystent: ChatGPT Codex. Poniżej zapis promptów z ćwiczenia i przygotowanych odpowiedzi.

## Wejście / prompty

```text
services:
  web:
    image: nginx
    ports:
      - "80:80"
  app:
    build: .
    ports
      - "3000:3000"
    depends_on:
      - db
  db:
    image: postgres
    environment:
      POSTGRES_PASSWORD=password
```

## Odpowiedź i rezultat

Dwa różne problemy: po `ports` brakuje dwukropka (błąd składni YAML), a `POSTGRES_PASSWORD=password` jest poprawnym skalarem YAML, lecz Compose wymaga tutaj mapy lub listy zmiennych. Poprawna postać to `POSTGRES_PASSWORD: ...` albo lista `- POSTGRES_PASSWORD=...`.

Oryginał: [docker-compose-original.yml](docker-compose-original.yml). Poprawiona, uruchamialna wersja wskazuje dołączony projekt `demo-node`, używa portu hosta 8081 dla nginx i wymaga hasła przez zmienną środowiskową:

```yaml
services:
  web:
    image: nginx:stable-alpine
    ports:
      - "127.0.0.1:8081:80"
  app:
    build: ./demo-node
    ports:
      - "127.0.0.1:3000:3000"
    depends_on:
      - db
  db:
    image: postgres:17-alpine
    environment:
      POSTGRES_PASSWORD: ${POSTGRES_PASSWORD:?Ustaw lokalnie POSTGRES_PASSWORD}
```

Walidacja bez uruchamiania usług: `POSTGRES_PASSWORD=validation-only docker compose config -q`. Ta wartość jest wyłącznie placeholderem do walidacji. `depends_on` ustala kolejność startu, ale w tej formie nie gwarantuje gotowości bazy. Przykładowa aplikacja nie korzysta jeszcze z PostgreSQL. Obraz i zapisane dane bazy wymagają świadomego wyboru wersji oraz wolumenu przed użyciem poza ćwiczeniem.

Źródło: [Compose services](https://docs.docker.com/reference/compose-file/services/).
