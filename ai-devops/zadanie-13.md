# Zadanie 13: Generowanie komentarzy dokumentacyjnych

Asystent: ChatGPT Codex. Poniżej zapis promptów z ćwiczenia i przygotowanych odpowiedzi.

## Wejście / prompty

```text
function fetchUserData(userId) {
  return fetch(`https://api.example.com/users/${userId}`)
    .then(response => {
      if (!response.ok) {
        throw new Error(`HTTP error! status: ${response.status}`);
      }
      return response.json();
    })
    .then(data => {
      return {
        name: data.name,
        email: data.email,
        lastLogin: new Date(data.lastLoginTimestamp)
      };
    })
    .catch(error => {
      console.error('Fetch error:', error);
      return null;
    });
}
```

```text
Dodaj do tej funkcji komentarze dokumentacyjne w formacie JSDoc.
```

## Odpowiedź i rezultat

Pliki [fetch-user.js](fetch-user.js) i [fetch-user-documented.js](fetch-user-documented.js) mają tę samą logikę; drugi dodaje JSDoc. Eksport CommonJS umożliwia uruchomienie testów. JSDoc używa komentarza `/** ... */`, tagów `@param`, `@returns` i `@example`; wspiera podpowiedzi IDE i generowanie dokumentacji.

Ważne: `.catch` loguje błąd i zwraca null, więc nie należy obiecywać `@throws` dla zwykłego błędu HTTP/sieci. Funkcja nie waliduje struktury JSON; `api.example.com` jest adresem przykładowym, dlatego testy podstawiają odpowiedź HTTP zamiast wysyłać prawdziwe zapytania. Nie zmieniano logiki w ćwiczeniu dokumentacyjnym.

```javascript
/**
 * Pobiera dane użytkownika i przekształca datę ostatniego logowania.
 * @param {string|number} userId Identyfikator użytkownika.
 * @returns {Promise<{name: string, email: string, lastLogin: Date}|null>}
 *   Dane użytkownika albo null po błędzie HTTP, sieci lub dekodowania JSON.
 * @example
 * const user = await fetchUserData(42);
 * if (user) console.log(user.name);
 * @description Wymaga globalnego fetch. Błędy są logowane i przechwytywane;
 * funkcja nie odrzuca Promise z powodu błędu pobierania. Nie waliduje schematu
 * odpowiedzi; niepoprawny timestamp może utworzyć Invalid Date.
 */
function fetchUserData(userId) {
  return fetch(`https://api.example.com/users/${userId}`)
    .then(response => {
      if (!response.ok) {
        throw new Error(`HTTP error! status: ${response.status}`);
      }
      return response.json();
    })
    .then(data => {
      return {
        name: data.name,
        email: data.email,
        lastLogin: new Date(data.lastLoginTimestamp)
      };
    })
    .catch(error => {
      console.error('Fetch error:', error);
      return null;
    });
}
module.exports = fetchUserData;
```
