# Zadanie 3: Podstawowe formatowanie promptu

Asystent: ChatGPT Codex. Poniżej zapis promptów z ćwiczenia i przygotowanych odpowiedzi.

## Wejście / prompty

```text
dockerfile node
```

```text
Napisz prosty Dockerfile dla aplikacji Node.js, który:
- używa Node 18 jako obrazu bazowego
- kopiuje pliki package.json i package-lock.json
- instaluje zależności
- kopiuje resztę plików aplikacji
- wystawia port 3000
- uruchamia aplikację poleceniem "npm start"
```

## Odpowiedź i rezultat

### Odpowiedź na „dockerfile node”

```dockerfile
FROM node:24
WORKDIR /app
COPY . .
RUN npm install
EXPOSE 3000
CMD ["npm", "start"]
```

To przykładowa interpretacja bardzo ogólnego promptu. Nie określono wersji, portu ani skryptu startowego, więc te elementy są założeniami asystenta. Kopiowanie całego projektu przed instalacją pogarsza wykorzystanie cache.

### Odpowiedź na prompt szczegółowy

```dockerfile
# Wersja wymagana przez zadanie 3; Node 18 jest EOL, tylko przykład dydaktyczny.
FROM node:18
WORKDIR /app
COPY package.json package-lock.json ./
RUN npm ci
COPY . .
EXPOSE 3000
CMD ["npm", "start"]
```

`npm ci` instaluje zależności na podstawie lockfile. Rozdzielenie COPY pozwala wykorzystać cache instalacji, jeśli zmieniają się tylko źródła. Prompt ustalił Node 18 i port 3000, dzięki czemu wynik łatwiej ocenić. `EXPOSE` dokumentuje port; publikację ustawia `-p` lub Compose. Node 18 jest już EOL — zachowano go wyłącznie w przykładzie wymaganym przez ćwiczenie. Działające demo używa Node 24, użytkownika node i `.dockerignore`.

Źródła: [COPY i EXPOSE](https://docs.docker.com/reference/dockerfile/), [cykl życia Node](https://nodejs.org/en/about/previous-releases).
