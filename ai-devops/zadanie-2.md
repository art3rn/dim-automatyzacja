# Zadanie 2: Porównanie odpowiedzi różnych modeli

Asystent: ChatGPT Codex. Poniżej zapis promptów z ćwiczenia i przygotowanych odpowiedzi.

## Wejście / prompty

```text
Wymień 5 korzyści z używania kontenerów Docker w środowisku programistycznym.
```

## Odpowiedź i rezultat

Otrzymano rzeczywiste, niezależne odpowiedzi dwóch modeli przez podzadania w Codex, bez kopiowania kontekstu poprzedniego modelu. Oba dostały identyczny prompt i limit maksymalnie 200 słów. Nazwy to identyfikatory użyte przy uruchomieniu, a nie nazwy modeli historycznych wymienionych przykładowo w kursie.

### Model A — gpt-6.2-sol

1. **Spójne środowisko pracy.** Zespół korzysta z tych samych wersji narzędzi i zależności, co ogranicza problemy typu „u mnie działa”.
2. **Szybkie wdrożenie nowych osób.** Polecenie `docker compose up` może uruchomić aplikację, bazę danych i inne potrzebne usługi.
3. **Izolacja zależności.** Różne projekty mogą używać różnych wersji bibliotek i środowisk uruchomieniowych na tym samym komputerze.
4. **Powtarzalne testy.** Środowisko testowe można odtworzyć z tej samej konfiguracji lokalnie i w potoku CI.
5. **Łatwe odtwarzanie środowiska.** Po nieudanym eksperymencie można odtworzyć kontener z obrazu i wrócić do znanej konfiguracji.

### Model B — gpt-6.1-sol

1. **Spójne środowisko** — wszyscy programiści korzystają z tych samych wersji bibliotek i narzędzi, co ogranicza problemy typu „u mnie działa”.

2. **Izolacja zależności** — każdy projekt ma własne środowisko, dzięki czemu różne wersje baz danych czy interpreterów nie powodują konfliktów.

3. **Szybkie uruchamianie projektu** — gotowa konfiguracja pozwala nowym członkom zespołu rozpocząć pracę bez ręcznego instalowania wszystkich usług.

4. **Łatwe odtwarzanie i testowanie** — kontenery można usuwać i tworzyć ponownie, uzyskując czyste środowisko do testów i diagnozowania błędów.

5. **Mniejsze zużycie zasobów niż maszyny wirtualne** — kontenery współdzielą jądro systemu gospodarza, dlatego zwykle uruchamiają się szybciej i potrzebują mniej pamięci.

### Porównanie

Oba modele podały dokładnie pięć korzyści i użyły przykładu konfliktów środowiska. A wyraźnie oddzielił powtarzalność CI od odtwarzania środowiska i podał konkretne polecenie Compose. B połączył odtwarzanie z testowaniem i dodał porównanie zasobów z VM; na macOS Docker działa przez linuksową maszynę wirtualną, więc ten punkt wymaga dopowiedzenia o narzucie całego środowiska. Obie odpowiedzi są krótkie, bez rozbudowanych przykładów kodu. Jedna próbka nie wystarcza do ogólnego rankingu jakości. [Oryginał A](modele/model-a.md), [oryginał B](modele/model-b.md).
