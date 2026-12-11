# GET /api/users

Zwraca stronicowaną listę użytkowników, opcjonalnie filtrowaną po roli.

| Parametr | Typ | Domyślnie | Ograniczenia |
|---|---|---|---|
| page | integer | 1 | Proponowana walidacja: minimum 1 |
| limit | integer | 10 | Maksimum 100; proponowane minimum 1 |
| role | string | brak | Opcjonalny filtr; lista dozwolonych ról zależy od aplikacji |

Przykład żądania:

```http
GET /api/users?page=1&limit=2&role=admin HTTP/1.1
Host: api.example.com
Accept: application/json
```

**Proponowany** format odpowiedzi 200 (przykładowe dane, nie odpowiedź działającego serwera):

```json
{
  "data": [{"id": 1, "name": "Przykładowy administrator", "roles": ["admin"]}],
  "pagination": {"page": 1, "limit": 2, "total": 1, "totalPages": 1}
}
```

Specyfikacja zadania nie ustala schematu odpowiedzi, autoryzacji ani formatu błędów. Propozycja: 400 dla niepoprawnego page/limit/role, 200 z pustą listą bez wyników; 401/403 tylko jeśli aplikacja wymaga uwierzytelniania i uprawnień. Nie przesądzono, czy limit >100 ma być odrzucany czy ograniczany do 100 — dokumentacja kontraktu powinna to rozstrzygnąć przed implementacją.
