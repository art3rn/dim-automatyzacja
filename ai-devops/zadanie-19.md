# Zadanie 19: Generowanie prostej dokumentacji

Asystent: ChatGPT Codex. Poniżej zapis promptów z ćwiczenia i przygotowanych odpowiedzi.

## Wejście / prompty

```text
Endpoint: GET /api/users
Zwraca listę użytkowników.
Parametry zapytania:
- page: numer strony (domyślnie 1)
- limit: liczba wyników na stronę (domyślnie 10, max 100)
- role: opcjonalny filtr według roli użytkownika
```

```text
Stwórz dokumentację tego endpointu w formacie Markdown, zawierającą opis, parametry, przykładowe żądanie i odpowiedź.
```

## Odpowiedź i rezultat

Gotowa dokumentacja: [api-docs.md](api-docs.md). Zawiera opis, parametry, przykład żądania i odpowiedzi. Rozróżnia dane ustalone w poleceniu od propozycji autora, np. kształtu JSON i zasad błędów. To istotne, bo model może uzupełnić brakujący kontrakt wiarygodnym, ale nieuzgodnionym formatem. Przed udostępnieniem klientom porównałbym opis z rzeczywistymi testami API/OpenAPI.
