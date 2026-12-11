# Zadanie 10: Generowanie prostego pliku .gitignore

Asystent: ChatGPT Codex. Poniżej zapis promptów z ćwiczenia i przygotowanych odpowiedzi.

## Wejście / prompty

```text
Stwórz plik .gitignore dla projektu Node.js, który używa Docker i przechowuje dane w lokalnej bazie MongoDB.
```

```text
Dlaczego ważne jest ignorowanie tych plików?
```

## Odpowiedź i rezultat

Plik [.gitignore](.gitignore) działa wewnątrz folderu ćwiczeń, aby zachować reguły wcześniejszej Automatyzacji. Pomija zależności `node_modules`, coverage, logi, lokalne `.env`, dane MongoDB i backupy SQL. `.env.example` może być zapisany, jeśli zawiera wyłącznie puste wartości lub opisy.

To ogranicza rozmiar repozytorium i ryzyko przypadkowego wysłania danych lokalnych. Lockfile `package-lock.json`, Dockerfile, Compose, kod i przykładowe dane z poleceń pozostają wersjonowane. `.gitignore` nie usuwa już śledzonych plików i nie cofa ujawnienia sekretu — ujawniony sekret należy unieważnić. W publicznym repo nie ma rzeczywistych haseł ani tokenów.
```gitignore
node_modules/
coverage/
*.log
.env
.env.*
!.env.example
data/mongodb/
backups/
*.sql
*.sql.gz
__pycache__/
.DS_Store
```
