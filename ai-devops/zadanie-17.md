# Zadanie 17: Generowanie kodu na podstawie opisu

Asystent: ChatGPT Codex. Poniżej zapis promptów z ćwiczenia i przygotowanych odpowiedzi.

## Wejście / prompty

```text
Potrzebuję funkcji JavaScript, która:
- przyjmuje tablicę obiektów reprezentujących zadania (każdy z polami: id, title, status)
- filtruje tylko zadania o statusie "completed"
- sortuje je według id (rosnąco)
- zwraca tablicę zawierającą tylko tytuły tych zadań
```

## Odpowiedź i rezultat

Implementacja: [task-filter.js](task-filter.js).

```javascript
function completedTaskTitles(tasks) {
  return tasks.filter(task => task.status === 'completed')
    .sort((a, b) => a.id - b.id).map(task => task.title);
}
module.exports = completedTaskTitles;
```

```js
const completedTaskTitles = require('./task-filter');
completedTaskTitles([
  {id: 10, title: 'Wdrożenie', status: 'completed'},
  {id: 1, title: 'Analiza', status: 'pending'},
  {id: 2, title: 'Testy', status: 'completed'}
]); // ['Testy', 'Wdrożenie']
```

`filter` tworzy nową tablicę, więc sortowanie nie zmienia wejścia. Komparator liczbowy jest potrzebny, aby 2 było przed 10. Dla pustej tablicy wynik to []; przy równych id stabilne sortowanie zachowuje kolejność wejścia. Założenie: obiekty mają opisane pola, a id jest liczbą.
