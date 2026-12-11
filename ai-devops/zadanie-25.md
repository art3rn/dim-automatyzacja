# Zadanie 25: Generowanie prostego Jenkinsfile

Asystent: ChatGPT Codex. Poniżej zapis promptów z ćwiczenia i przygotowanych odpowiedzi.

## Wejście / prompty

```text
Wygeneruj prosty Jenkinsfile dla aplikacji Node.js, który będzie zawierał etapy:
- checkout kodu z repozytorium
- instalacja zależności (npm install)
- uruchomienie testów (npm test)
- budowanie aplikacji (npm run build)
- budowanie obrazu Docker
- publikowanie obrazu do rejestru Docker

Użyj składni deklaratywnej Jenkinsa.
```

```text
Wyjaśnij, co dokładnie dzieje się w każdym etapie tego Jenkinsfile i jakie są najlepsze praktyki przy tworzeniu pipeline'ów Jenkins.
```

## Odpowiedź i rezultat

Plik [Jenkinsfile](Jenkinsfile) używa deklaratywnego pipeline. Agent o etykiecie docker-node musi mieć Node 24/npm, Docker CLI, dostęp do daemona i internet; wymagane są Git, Pipeline oraz Docker Pipeline. Pipeline powinien pochodzić z **Multibranch Pipeline** repozytorium dim-automatyzacja, Script Path: `ai-devops/Jenkinsfile`.

| Etap | Działanie |
|---|---|
| Checkout | `checkout scm` pobiera dokładny kod gałęzi |
| Install | `npm install` zgodnie z poleceniem; w utrzymywanym CI preferuj npm ci z lockfile |
| Test | `npm test` uruchamia test dołączonej aplikacji demo-node |
| Build | `npm run build` w tym minimalnym demo sprawdza składnię serwera |
| Docker Build | Buduje obraz z kontekstu ai-devops/demo-node i tagiem BUILD_NUMBER |
| Docker Publish | Tylko main; loguje przez credentials ID i publikuje ten sam tag |

Przed uruchomieniem uzupełnij trwałą zmienną środowiskową DOCKER_NAMESPACE i poświadczenie typu Username/Password o ID dockerhub-credentials. Hasłem powinien być token rejestru z ograniczonymi uprawnieniami. Plik nie zawiera tokenu. Docker.withRegistry ogranicza logowanie do bloku publikacji; logowanie obsługuje plugin. Chroniona gałąź i zaufany Jenkinsfile są potrzebne, aby kod z niezaufanych PR nie otrzymał sekretu.

Timeout, blokada równoległych uruchomień i unikalny tag ograniczają konflikty. Publikacja obrazu nie jest jeszcze wdrożeniem aplikacji. W ćwiczeniu wykonano test/build demo, ale nie publikowano do cudzego rejestru ani nie tworzono danych logowania.

Źródła: [Pipeline syntax](https://www.jenkins.io/doc/book/pipeline/syntax/), [Docker Pipeline](https://www.jenkins.io/doc/book/pipeline/docker/).

Namespace ustaw raz w konfiguracji folderu Jenkins lub Manage Jenkins → System → Global properties → Environment variables: DOCKER_NAMESPACE=twoj_namespace. Automatyczne wywołania zachowają tę konfigurację. Gałęzie robocze budują obraz z lokalnym tagiem, bez namespace i credentials. Publikacja na main wymaga wcześniej skonfigurowanego namespace i uprawnień rejestru.

Weryfikacja: końcowy plik zaakceptował rzeczywisty walidator deklaratywnego pipeline w Jenkins 2.580.3. Wersja z literówką została odrzucona. [Wynik](wyniki/jenkins-live-validation.txt).
