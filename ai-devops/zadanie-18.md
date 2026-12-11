# Zadanie 18: Analiza wymagań bezpieczeństwa

Asystent: ChatGPT Codex. Poniżej zapis promptów z ćwiczenia i przygotowanych odpowiedzi.

## Wejście / prompty

```text
Jakie są 5 kluczowych praktyk bezpieczeństwa dla aplikacji Dockerowych w środowisku produkcyjnym?
```

```text
Jak mogę zaimplementować pierwszą z tych praktyk w moim Dockerfile i docker-compose.yml?
```

## Odpowiedź i rezultat

Pięć praktyk:

1. Uruchamiaj aplikację jako użytkownik bez roota i ogranicz uprawnienia kontenera.
2. Stosuj małe, wspierane obrazy, regularne aktualizacje i skan podatności; przypinaj digest w wydaniu produkcyjnym.
3. Przekazuj sekrety przez menedżer sekretów lub dedykowane pliki z ograniczonym dostępem; nie dodawaj ich do obrazu/Git.
4. Ogranicz publikowane porty i ruch sieciowy do potrzebnych połączeń, używaj TLS na granicach usług.
5. Ustaw limity zasobów, healthcheck, logi i monitoring; testuj odtwarzanie oraz aktualizacje.

**Implementacja pierwszej praktyki:** [demo-node/Dockerfile](demo-node/Dockerfile) używa `USER node`, a [docker-compose-secure.yml](docker-compose-secure.yml) dodaje read_only, cap_drop, no-new-privileges i mały /tmp. Aplikacja na porcie 3000 nie wymaga uprawnienia do portów <1024.

```dockerfile
FROM node:24-bookworm-slim
WORKDIR /app
COPY --chown=node:node package.json package-lock.json ./
RUN npm ci --omit=dev
COPY --chown=node:node server.js ./
USER node
EXPOSE 3000
CMD ["node", "server.js"]
```

```yaml
services:
  app:
    build: ./demo-node
    user: "1000:1000"
    read_only: true
    tmpfs:
      - /tmp:rw,noexec,nosuid,size=32m
    cap_drop:
      - ALL
    security_opt:
      - no-new-privileges:true
    ports:
      - "127.0.0.1:3000:3000"
    mem_limit: 256m
    cpus: 0.5
```

Walidacja: `docker compose -f docker-compose-secure.yml config -q`. To konfiguracja przykładu; każda aplikacja może potrzebować innych katalogów zapisu. [Dokumentacja Compose](https://docs.docker.com/reference/compose-file/services/).
