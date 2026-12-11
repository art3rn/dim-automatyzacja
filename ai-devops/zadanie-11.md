# Zadanie 11: Generowanie prostego testu jednostkowego

Asystent: ChatGPT Codex. Poniżej zapis promptów z ćwiczenia i przygotowanych odpowiedzi.

## Wejście / prompty

```text
function sum(a, b) {
  return a + b;
}
```

```text
Napisz prosty test jednostkowy dla tej funkcji używając Jest. Wyjaśnij, czym jest Jest, jak go zainstalować w projekcie i jak uruchomić ten test. Podaj również strukturę plików projektu.
```

## Odpowiedź i rezultat

[sum.js](sum.js) eksportuje funkcję, a [sum.test.js](sum.test.js) sprawdza `sum(2, 3) === 5`. Jest to runner testów i biblioteka asercji.

```text
ai-devops/
  package.json
  package-lock.json
  sum.js
  sum.test.js
  tests/functions.test.js
```

Instalacja i uruchomienie z folderu ai-devops:

```sh
npm ci
npm test
# tylko prosty test z ćwiczenia:
npm test -- sum.test.js
```

Projekt przypina Jest 30.2.0 i wymaga Node 22+. Dodatkowe testy obejmują zero i liczby ujemne. Pliki lock opisują dokładne zależności; node_modules nie trafia do Git.
```javascript
const sum = require('./sum');
test('dodaje dwie liczby', () => { expect(sum(2, 3)).toBe(5); });
```
