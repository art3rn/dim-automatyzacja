# Zadanie 29: Generowanie szablonu konfiguracji Jenkins

Asystent: ChatGPT Codex. Poniżej zapis promptów z ćwiczenia i przygotowanych odpowiedzi.

## Wejście / prompty

```text
Wygeneruj szablon Jenkins Configuration as Code (JCasC) w formacie YAML, który konfiguruje:
- podstawowe ustawienia Jenkins (liczba wykonawców, timeout)
- globalny katalog narzędzi (Maven, Node.js, Docker)
- podstawowe wtyczki
- przykładowe zadanie typu pipeline
```

```text
Wyjaśnij, jak używać tego pliku konfiguracyjnego z Jenkinsem. Podaj kroki instalacji i uruchomienia Jenkinsa z tym szablonem.
```

## Odpowiedź i rezultat

Szablon: [jenkins-casc.yaml](jenkins-casc.yaml), lista wtyczek: [plugins.txt](plugins.txt), obraz: [Dockerfile.jenkins](Dockerfile.jenkins), uruchomienie: [docker-compose-jenkins.yml](docker-compose-jenkins.yml).

JCasC **konfiguruje zainstalowane wtyczki, nie instaluje ich**. Dlatego Dockerfile uruchamia jenkins-plugin-cli z plugins.txt przed startem. Node, Maven i Docker CLI są instalowane w obrazie, a katalog tool rejestruje ich rzeczywiste ścieżki. Docker CLI nie daje automatycznie działającego daemona — pipeline budujący obrazy potrzebuje osobnego przygotowanego agenta; demonstracyjne zadanie Hello go nie wymaga.

`numExecutors: 2` konfiguruje dwa wykonawce osobnego demo. Timeout 20 minut jest ustawiony przez options pipeline, bo nie istnieje uniwersalny klucz root `jenkins.timeout` dla wszystkich potoków. W środowisku produkcyjnym kontroler zwykle nie wykonuje buildów; należy użyć osobnych agentów.

Instrukcja dla nowej, odizolowanej instancji:

```sh
# W folderze ai-devops; ustaw osobne silne hasło lokalnie.
read -s JENKINS_ADMIN_PASSWORD
export JENKINS_ADMIN_PASSWORD
# Budowanie instaluje wymagane wtyczki z oficjalnego update center:
docker compose -p ai-devops-casc -f docker-compose-jenkins.yml up --build -d
# Otwórz http://localhost:8082 i zaloguj się jako admin.
# Zarządzaj Jenkins -> Configuration as Code -> View Configuration / Check.
```

Hasło trafia z env do JCasC i nie jest zapisane w YAML. Nie publikuj pliku .env. `CASC_JENKINS_CONFIG` wskazuje plik w obrazie. Named volume jest osobny, port tylko 127.0.0.1:8082; nie używa istniejącego JENKINS_HOME ani portu 8080. Nie montuje socketu Docker hosta. Po zmianie YAML przebuduj obraz i sprawdź konfigurację na tej instancji. Przed utrzymywanym wdrożeniem przypnij zgodny zestaw wersji wtyczek i obrazu po testach, zamiast polegać na ruchomych tagach.

Przeprowadzona walidacja Compose i składni YAML nie zastępuje uruchomienia pełnej kombinacji wersji JCasC/pluginów. W ćwiczeniu przygotowano wymagany szablon i instrukcję, nie zastępowano konfiguracji Twojego działającego wcześniej Jenkinsa.

Źródła: [JCasC](https://github.com/jenkinsci/configuration-as-code-plugin), [Plugin Installation Manager](https://github.com/jenkinsci/plugin-installation-manager-tool).

Weryfikacja rzeczywista: zbudowano obraz i uruchomiono osobną instancję Jenkins 2.580.3 z końcowym YAML; JCasC utworzył AI-DevOps-Demo, a wszystkie wymagane wtyczki były aktywne. Node w obrazie: 24.24.0, Maven 3.9.9, JDK 21.0.13.1. Usunięto przestarzały atrybut excludeClientIPFromCrumb po jego odrzuceniu przez schemat. Nie uruchamiano buildów i nie tworzono tokenów API. [Wynik](wyniki/jenkins-live-validation.txt), [wersje pluginów](wyniki/plugins-versions.txt).
