# Zadanie 27: Generowanie diagramu Mermaid dla potoku Jenkins

Asystent: ChatGPT Codex. Poniżej zapis promptów z ćwiczenia i przygotowanych odpowiedzi.

## Wejście / prompty

```text
Stwórz diagram Mermaid przedstawiający typowy pipeline CI/CD w Jenkinsie dla aplikacji webowej. Uwzględnij etapy: checkout kodu, budowanie, testowanie, analiza statyczna kodu, bezpieczeństwo, budowanie obrazu Docker, testy integracyjne, wdrożenie na środowisko staging i produkcja.
```

## Odpowiedź i rezultat

Kod i podgląd: [jenkins-pipeline.md](jenkins-pipeline.md), [diagramy/jenkins.mmd](diagramy/jenkins.mmd). Diagram pokazuje kolejność zależności i bramki pomiędzy etapami. Nie twierdzi, że dołączony prosty Jenkinsfile implementuje wszystkie etapy tego projektu docelowego.

Checkout dostarcza źródła do buildu. Testy jednostkowe, analiza statyczna i kontrole bezpieczeństwa muszą przejść przed budowaniem i akceptacją obrazu; w praktyce część z nich może działać równolegle. Testy integracyjne uruchamiają zbudowany obraz w odizolowanym środowisku. Dopiero zaakceptowany artefakt przechodzi na staging, a potem na produkcję po zatwierdzeniu. Promowany powinien być ten sam digest obrazu, bez ponownego budowania. Healthcheck po wdrożeniu prowadzi do monitoringu lub rollbacku.

```mermaid
flowchart TD
    C[Checkout kodu] --> B[Budowanie]
    B --> T[Testy jednostkowe]
    T --> A[Analiza statyczna]
    A --> S[Kontrole bezpieczeństwa]
    S --> D[Budowanie obrazu Docker]
    D --> I[Testy integracyjne obrazu]
    I --> Q{Wszystkie bramki spełnione?}
    Q -->|nie| F[Zatrzymanie i raport]
    Q -->|tak| ST[Wdrożenie staging]
    ST --> SM[Testy smoke na staging]
    SM --> AP{Akceptacja wdrożenia}
    AP -->|tak| P[Wdrożenie produkcja]
    AP -->|nie| W[Oczekiwanie lub przerwanie]
    P --> H{Health check}
    H -->|OK| O[Monitoring]
    H -->|błąd| R[Rollback]
```

Weryfikacja: kod wklejono do Mermaid Live Editor 12.4.1; diagram wyrenderował się bez błędu. [Zapisany SVG](diagramy/jenkins.svg).
