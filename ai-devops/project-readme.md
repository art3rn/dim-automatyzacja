# Simple Task API

REST API do zarządzania zadaniami w Node.js, Express i MongoDB. Obejmuje CRUD, filtrowanie statusu i priorytetu oraz autoryzację użytkowników.

> To przykładowa dokumentacja projektu opisanego w zadaniu, nie gotowa implementacja tego API w tym repozytorium. Poniższe nazwy plików, endpointy auth i schemat odpowiedzi są propozycją kontraktu.

## Instalacja

W docelowym projekcie potrzebne są Node LTS, MongoDB, package.json, package-lock.json i punkt startowy aplikacji. Po pobraniu kodu:

```sh
npm ci
cp .env.example .env
# Uzupełnij lokalnie PORT, MONGODB_URI i sekret autoryzacji.
npm start
```

Proponowane ustawienia: PORT=3000, MONGODB_URI wskazujący lokalną bazę simple_tasks. Sekret auth generuj lokalnie, nie wersjonuj go. Projekt powinien dostarczyć .env.example i skrypt start przed użyciem tych poleceń.

## Użycie

Propozycja: po zalogowaniu pobierz token i prześlij go w nagłówku Authorization. Przykład bez rzeczywistego sekretu:

```sh
curl -H "Authorization: Bearer $ACCESS_TOKEN" \
  'http://localhost:3000/api/tasks?status=completed&priority=high'
```

## Endpointy API

| Metoda | Ścieżka | Działanie |
|---|---|---|
| POST | /api/auth/register | Proponowana rejestracja użytkownika |
| POST | /api/auth/login | Proponowane logowanie i pobranie tokenu |
| GET | /api/tasks | Lista; opcjonalne status i priority |
| POST | /api/tasks | Utworzenie zadania |
| GET | /api/tasks/:id | Odczyt zadania |
| PATCH | /api/tasks/:id | Aktualizacja pól |
| DELETE | /api/tasks/:id | Usunięcie zadania |

Proponowane ciało utworzenia: {"title":"Testy","status":"pending","priority":"high"}. API powinno walidować dane i ograniczać dostęp do zadań uprawnionego użytkownika. Statusy 200/201/204, 400, 401/403 i 404 należy potwierdzić implementacją. Nie określono jeszcze mechanizmu przechowywania tokenów, haseł ani stronicowania.
