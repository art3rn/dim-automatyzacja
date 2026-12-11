# Zadanie 14: Wyjaśnienie fragmentu logów

Asystent: ChatGPT Codex. Poniżej zapis promptów z ćwiczenia i przygotowanych odpowiedzi.

## Wejście / prompty

```text
May 19 10:15:32 server dockerd[1234]: time="2025-05-19T10:15:32.123456789Z" level=info msg="Container 78a2b3c4 health status changed from starting to healthy"
May 19 10:16:45 server dockerd[1234]: time="2025-05-19T10:16:45.987654321Z" level=info msg="Container 78a2b3c4 failed to connect to 172.17.0.3:5432: connection refused"
May 19 10:16:47 server dockerd[1234]: time="2025-05-19T10:16:47.246813579Z" level=warning msg="Container 78a2b3c4 health status changed from healthy to unhealthy"
```

```text
Co się dzieje w tych logach? Jakie problemy można zidentyfikować?
```

## Odpowiedź i rezultat

**10:15:32:** healthcheck kontenera 78a2b3c4 przechodzi ze starting do healthy.

**10:16:45:** próba połączenia z 172.17.0.3:5432 otrzymuje `connection refused`; na docelowym adresie/porcie nie było akceptującego połączenia procesu albo nastąpiło aktywne odrzucenie. Port 5432 sugeruje PostgreSQL, ale sam port tego nie dowodzi.

**10:16:47:** stan zdrowia zmienia się na unhealthy. Korelacja czasowa sugeruje związek z niedostępną zależnością; nie wystarcza do pewnego przypisania przyczyny.

Sprawdziłbym logi aplikacji i bazy, restarty/OOM, konfigurację hosta i portu, wspólną sieć oraz healthcheck. Nazwa usługi Compose, np. db:5432, jest stabilniejsza niż zapisany adres kontenera. Readiness zależności i retry z backoff pomagają przy chwilowym opóźnieniu, ale nie naprawią błędnej konfiguracji. Nie wyłączałbym healthchecka, aby ukryć symptom.
