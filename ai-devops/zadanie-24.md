# Zadanie 24: Interpretacja danych wydajnościowych

Asystent: ChatGPT Codex. Poniżej zapis promptów z ćwiczenia i przygotowanych odpowiedzi.

## Wejście / prompty

```text
Metryki serwera API (ostatnie 24h):
- Średni czas odpowiedzi: 230ms
- 95 percentyl czasu odpowiedzi: 450ms
- 99 percentyl czasu odpowiedzi: 1200ms
- Liczba zapytań: 15,000
- Liczba błędów 5xx: 120
- Użycie CPU: średnio 45%, max 80%
- Użycie pamięci: średnio 2.1GB, max 3.5GB (z 4GB dostępnych)
```

```text
Zinterpretuj te dane. Czy widzisz jakieś potencjalne problemy? Co sugerujesz, aby poprawić wydajność?
```

## Odpowiedź i rezultat

Błędy 5xx to 120/15000 = **0,8%**, czyli 99,2% żądań bez 5xx. To nie jest pełna dostępność usługi, bo brak informacji o timeoutach i pozostałych błędach. Jeśli celem byłoby 99,9%, dopuszczalne byłoby około 15 błędów w tej próbce, więc 120 przekraczałoby taki budżet ośmiokrotnie; jest to przykład SLO, nie wymaganie z polecenia.

P95 450 ms oznacza, że około 95% obserwacji nie przekracza tej wartości. P99 1200 ms pokazuje długi ogon; około 1% próbek to rząd 150 żądań. Średnia 230 ms ukrywa te wolne żądania. Nie można z tych agregatów ustalić konkretnej przyczyny ani rozkładu czasowego.

Pamięć średnio 2,1/4 GB = 52,5%, szczyt 3,5/4 GB = 87,5%: pozostaje około 0,5 GB zapasu. Brak trendu uniemożliwia stwierdzenie wycieku. CPU 45% średnio, max 80% samo w sobie nie dowodzi trwałego przeciążenia. Średni ruch 15000/86400 ≈ 0,174 żądania/s może ukrywać duże krótkie skoki.

Najpierw rozdzieliłbym metryki po endpointach, kodach i czasie; skorelował wolne żądania oraz 5xx z trace, zapytaniami DB, GC, restartami i pulami połączeń. Potem zoptymalizował potwierdzone wąskie gardło: indeksy DB, N+1, cache, timeouty, limity równoległości. Dodałbym SLO, alerty i test obciążenia porównujący P95/P99 oraz błędy przed i po zmianie. Więcej CPU/RAM bez diagnozy może zwiększyć koszt bez usunięcia przyczyny.
