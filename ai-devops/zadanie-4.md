# Zadanie 4: Określanie roli w promptach

Asystent: ChatGPT Codex. Poniżej zapis promptów z ćwiczenia i przygotowanych odpowiedzi.

## Wejście / prompty

```text
Jak rozwiązać problem z dużym zużyciem pamięci przez kontener Docker?
```

```text
Jesteś doświadczonym DevOps Engineerem z 10-letnim doświadczeniem. Jak rozwiązać problem z dużym zużyciem pamięci przez kontener Docker?
```

## Odpowiedź i rezultat

### Odpowiedź na pytanie bez roli

Sprawdź `docker stats`, aby zobaczyć, który kontener zużywa pamięć. Porównaj zużycie z limitem i sprawdź logi oraz `docker inspect`, zwłaszcza `State.OOMKilled`. Jeśli zużycie rośnie przy stałym obciążeniu, wykonaj profilowanie aplikacji; przyczyną może być wyciek, duży cache albo zbyt duża liczba równoległych operacji. Ustal limit pamięci w Compose, ale dobierz go do realnego zapotrzebowania.

### Odpowiedź z rolą doświadczonego DevOps Engineera

Najpierw odróżniłbym limit kontenera od presji pamięci hosta i pamięć roboczą od cache. Zebrałbym wykresy working set/RSS, zdarzenia OOM, restarty, obciążenie i zmiany wersji; sam kod 137 nie dowodzi OOM, bo może oznaczać inny SIGKILL. Następnie odtworzyłbym reprezentatywne obciążenie w środowisku testowym i porównał profil sterty przed i po żądaniach. Sprawdziłbym pule połączeń, cache, bufory, limity workerów oraz zachowanie GC/runtime względem limitu kontenera. Zmianę limitów i poprawkę aplikacji wdrożyłbym z monitoringiem restartów oraz opóźnień i planem cofnięcia. Zwiększenie limitu może doraźnie pomóc, ale nie potwierdza usunięcia przyczyny.

**Obserwacja:** drugi wariant rozdziela diagnozę i działanie doraźne oraz dodaje plan weryfikacji. Sama deklaracja „10 lat doświadczenia” nie daje modelowi rzeczywistych kwalifikacji ani nie gwarantuje prawdy. Do diagnozy potrzebne są metryki konkretnej aplikacji; tutaj ich nie podano.

Źródło: [Docker — ograniczenia pamięci](https://docs.docker.com/engine/containers/resource_constraints/).
