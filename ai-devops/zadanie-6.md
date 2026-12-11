# Zadanie 6: Pierwszy diagram Mermaid

Asystent: ChatGPT Codex. Poniżej zapis promptów z ćwiczenia i przygotowanych odpowiedzi.

## Wejście / prompty

```text
Stwórz prosty diagram Mermaid pokazujący proces CI/CD: commit → build → test → deploy.
```

## Odpowiedź i rezultat

Kod źródłowy: [diagramy/ci-cd.mmd](diagramy/ci-cd.mmd).

```mermaid
flowchart LR
    C[Commit] --> B[Build]
    B --> T[Test]
    T -->|sukces| D[Deploy]
    T -->|błąd| X[Zatrzymanie potoku]
```

Commit uruchamia budowanie; testy sprawdzają wynik budowania. Sukces otwiera drogę do wdrożenia, a błąd zatrzymuje potok. Diagram celowo nie pokazuje osobnych środowisk ani zatwierdzenia produkcji — rozbudowany wariant jest w zadaniu 27. Podgląd SVG znajduje się obok źródła po renderowaniu diagramu.

Weryfikacja: kod wklejono do Mermaid Live Editor 12.4.1; diagram wyrenderował się bez błędu. [Zapisany SVG](diagramy/ci-cd.svg).
