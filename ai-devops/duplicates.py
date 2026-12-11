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
