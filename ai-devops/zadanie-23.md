# Zadanie 23: Analiza złożoności algorytmu

Asystent: ChatGPT Codex. Poniżej zapis promptów z ćwiczenia i przygotowanych odpowiedzi.

## Wejście / prompty

```text
function findPairs(arr, targetSum) {
  const pairs = [];
  for (let i = 0; i < arr.length; i++) {
    for (let j = i + 1; j < arr.length; j++) {
      if (arr[i] + arr[j] === targetSum) {
        pairs.push([arr[i], arr[j]]);
      }
    }
  }
  return pairs;
}
```

```text
Jaka jest złożoność czasowa i pamięciowa tego algorytmu? Czy można go zoptymalizować?
```

## Odpowiedź i rezultat

Oryginał: [find-pairs.js](find-pairs.js), poprawka: [find-pairs-optimized.js](find-pairs-optimized.js).

Dwie pętle dają O(n²) czasu. Pomijając wynik, pamięć pomocnicza jest O(1); wynik zajmuje O(k), gdzie k to liczba pasujących par indeksów, do O(n²).

Wersja z mapą pozycji zachowuje każdą parę i kolejność i, potem j, w tym powtórzenia. Dla bezpiecznych liczb całkowitych buduje indeksy w O(n), a przesuwanie kursorów łącznie przegląda co najwyżej n pozycji. Czas wynosi oczekiwane O(n+k), pamięć O(n+k). Jeśli wszystkie pary pasują, nie można zejść poniżej czasu i pamięci potrzebnych na ich zwrócenie.

Dla liczb zmiennoprzecinkowych lub innych wartości skrypt używa oryginału, aby zachować zachowanie operatora + i porównań JavaScript, bez błędów wynikających z odwracania zaokrąglonego dodawania przez odejmowanie. Ta ścieżka nadal ma O(n²). Nie zastępuje wyniku zbiorem unikalnych wartości, bo zmieniłoby to kontrakt.

```js
const findPairs = require('./find-pairs-optimized');
findPairs([1, 2, 1, 2], 3);
// [[1,2], [1,2], [2,1], [1,2]]
```

```javascript
const originalFindPairs = require('./find-pairs');
function findPairs(arr, targetSum) {
  // Szybka ścieżka dla dokładnej arytmetyki całkowitej. Inne wartości
  // zachowują oryginalną semantykę JS, w tym zaokrąglenia double.
  if (!Number.isSafeInteger(targetSum) || !arr.every(Number.isSafeInteger)) {
    return originalFindPairs(arr, targetSum);
  }
  const positions = new Map();
  arr.forEach((value, i) => {
    if (!positions.has(value)) positions.set(value, []);
    positions.get(value).push(i);
  });
  const cursors = new Map();
  const pairs = [];
  arr.forEach((value, i) => {
    const complement = targetSum - value;
    if (!Number.isSafeInteger(complement)) return;
    const indexes = positions.get(complement) || [];
    let start = cursors.get(complement) || 0;
    while (start < indexes.length && indexes[start] <= i) start++;
    cursors.set(complement, start);
    for (let k = start; k < indexes.length; k++) pairs.push([value, arr[indexes[k]]]);
  });
  return pairs;
}
module.exports = findPairs;
```
