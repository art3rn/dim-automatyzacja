# Zadanie 5: Wizualizacja ASCII Art

Asystent: ChatGPT Codex. Poniżej zapis promptów z ćwiczenia i przygotowanych odpowiedzi.

## Wejście / prompty

```text
Stwórz prosty diagram ASCII Art przedstawiający połączenie klienta, serwera aplikacji i bazy danych.
```

```text
Dodaj do diagramu opisy elementów i kierunki przepływu danych.
```

## Odpowiedź i rezultat

### Pierwszy diagram

```text
[Klient] ----> [Serwer aplikacji] ----> [Baza danych]
```

### Diagram po doprecyzowaniu

```text
+-----------------+   żądanie HTTPS    +--------------------+
| Klient          | ----------------> | Serwer aplikacji   |
| przeglądarka    | <---------------- | walidacja i logika |
+-----------------+   odpowiedź JSON  +---------+----------+
                                                | SQL / zapytanie
                                                v
                                      +--------------------+
                                      | Baza danych        |
                                      | trwały zapis       |
                                      +---------+----------+
                                                |
                                      wynik ----+--> serwer
```

Klient komunikuje się z API serwera. Serwer sprawdza dane, wykonuje operację w bazie i zwraca odpowiedź. Diagram jest uproszczeniem: kierunek strzałki opisuje wiadomość, a nie zestawienie osobnego połączenia dla każdej odpowiedzi.
