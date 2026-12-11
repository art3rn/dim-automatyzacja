# Zadanie 26: Analiza i poprawa istniejącego Jenkinsfile

Asystent: ChatGPT Codex. Poniżej zapis promptów z ćwiczenia i przygotowanych odpowiedzi.

## Wejście / prompty

```text

pipeline {
    agent any
    stages {
        stage('Build') {
            stesp {
                sh 'npm install'
                sh 'npm build'
            }
        }
        stage('Test') {
            steps {
                sh 'npm test'
            }
        }
        stage('Deploy') {
            steps {
                sh 'docker build -t myapp .'
                sh 'docker push myapp:latest'
            }
            when {
                branch 'master'
            }
        }
    }
}
```

```text

Ten Jenkinsfile zawiera kilka błędów. Znajdź je i zaproponuj poprawioną wersję. Wyjaśnij, jakie były problemy i jak je naprawiłeś.
```

## Odpowiedź i rezultat

Pliki [Jenkinsfile-with-errors](Jenkinsfile-with-errors) i [Jenkinsfile-fixed](Jenkinsfile-fixed).

1. `stesp` jest literówką — ma być `steps`, inaczej deklaratywny pipeline jest nieprawidłowy.
2. `npm build` zastąpiono `npm run build`, które uruchamia skrypt z package.json.
3. Dodano jawny checkout; automatyczny checkout jest możliwy w Pipeline from SCM, więc jego brak nie jest bezwarunkowym błędem oryginału.
4. Build i push używają tego samego obrazu, z unikalnym tagiem; przed publikacją obraz otrzymuje tag w przestrzeni nazw rejestru. Samo myapp:latest nie wskazuje właściwego repozytorium użytkownika.
5. Dodano logowanie przez Docker Pipeline i credentials ID, bez hasła w kodzie.
6. `master` zmieniono na main, bo tak nazywa się gałąź tego repo. Nazwa master sama w sobie nie jest błędem. `when` może występować po steps w opisie stage; nie przedstawiam tego jako błędu składni. Warunek branch wymaga Multibranch Pipeline.
7. `npm ci` daje odtwarzalną instalację na podstawie lockfile; polecenia uruchamiają się w folderze dołączonego demo.

Etap nazwany Deploy buduje i publikuje obraz, lecz nie wdraża usługi na serwer — nazwa jest zachowana z przykładu. Agent/credentials/zmienna środowiskowa są takie jak w zadaniu 25.

Dodany etap Docker Build działa również na gałęziach roboczych z lokalnym tagiem. Dopiero Deploy na main wymaga trwałej DOCKER_NAMESPACE z konfiguracji folderu/globalnego środowiska. Nie polega na pustym domyślnym parametrze przy automatycznych wywołaniach.

Weryfikacja: końcowy plik zaakceptował rzeczywisty walidator deklaratywnego pipeline w Jenkins 2.580.3. Wersja z literówką została odrzucona. [Wynik](wyniki/jenkins-live-validation.txt).
