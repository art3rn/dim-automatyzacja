# Zadanie 12: Optymalizacja prostego skryptu

Asystent: ChatGPT Codex. Poniżej zapis promptów z ćwiczenia i przygotowanych odpowiedzi.

## Wejście / prompty

```text
def find_duplicates(list_of_items):
    duplicates = []
    for i in range(len(list_of_items)):
        for j in range(i+1, len(list_of_items)):
            if list_of_items[i] == list_of_items[j] and list_of_items[i] not in duplicates:
                duplicates.append(list_of_items[i])
    return duplicates
```

```text
Czy ten kod można zoptymalizować? Jeśli tak, zaproponuj bardziej wydajną wersję.
```

## Odpowiedź i rezultat

Oryginał: [duplicates-original.py](duplicates-original.py); poprawka: [duplicates.py](duplicates.py).

Oryginał porównuje pary indeksów w dwóch pętlach, a sprawdzenie członkostwa w rosnącej liście też jest liniowe. Ścisłe oszacowanie najgorszego przypadku to O(n³), nie tylko O(n²); np. długa lista wcześniej wykrytych duplikatów, po której porównywany jest liczny blok jednej nowej powtarzającej się wartości. Pamięć wyniku to O(n).

Wersja ze słownikiem zlicza elementy w oczekiwanym O(n) czasu i O(n) pamięci pomocniczej. Zachowuje kolejność pierwszych wystąpień: `[2,1,1,2]` daje `[2,1]`, a nie `[1,2]`. Dla niehashowalnych elementów, np. list, wraca do porównań zgodnych z oryginałem; ta ścieżka może mieć O(n²). Założenie: wejście jest listą elementów o zwykłej, spójnej relacji równości i haszowania.

```python
"""Duplikaty w kolejności ich pierwszego wystąpienia."""
def find_duplicates(list_of_items):
    try:
        counts = {}
        for item in list_of_items:
            counts[item] = counts.get(item, 0) + 1
        return [item for item, count in counts.items() if count > 1]
    except TypeError:
        # Listy i słowniki nie są hashable. Zachowujemy obsługę z oryginału.
        duplicates = []
        for i, item in enumerate(list_of_items):
            if item not in duplicates and item in list_of_items[i + 1:]:
                duplicates.append(item)
        return duplicates
```
