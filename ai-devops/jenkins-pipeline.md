# Diagram pipeline Jenkins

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
