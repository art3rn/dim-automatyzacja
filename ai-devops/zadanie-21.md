# Zadanie 21: Transformacja danych

Asystent: ChatGPT Codex. Poniżej zapis promptów z ćwiczenia i przygotowanych odpowiedzi.

## Wejście / prompty

```text
{
  "users": [
    {
      "id": 1,
      "name": "Jan Kowalski",
      "email": "jan@example.com",
      "roles": ["admin", "user"]
    },
    {
      "id": 2,
      "name": "Anna Nowak",
      "email": "anna@example.com",
      "roles": ["user"]
    }
  ]
}
```

```text
Przekształć te dane JSON do formatu CSV z kolumnami: id, name, email, roles.
```

## Odpowiedź i rezultat

Pliki [users.json](users.json) oraz [users.csv](users.csv) zawierają dane z polecenia. [json-to-csv.py](json-to-csv.py) pozwala odtworzyć konwersję:

```sh
python3 json-to-csv.py users.json users.csv
```

CSV nie ma typu tablicowego, dlatego `roles` zapisano jako tekst JSON w jednej komórce. Biblioteka csv poprawnie cytuje cudzysłowy i przecinki; odczyt pola przez json.loads przywraca listę. UTF-8 zachowuje polskie znaki. Przy dużych zbiorach warto rozważyć osobną tabelę user_roles lub format zachowujący strukturę, np. JSON Lines. Otwarcie nieufnych danych w arkuszu wymaga dodatkowego uwzględnienia komórek interpretowanych jako formuły; przykład z polecenia ich nie zawiera.

```csv
id,name,email,roles
1,Jan Kowalski,jan@example.com,"[""admin"", ""user""]"
2,Anna Nowak,anna@example.com,"[""user""]"
```
