# Zadanie 22: Generowanie README dla projektu

Asystent: ChatGPT Codex. Poniżej zapis promptów z ćwiczenia i przygotowanych odpowiedzi.

## Wejście / prompty

```text
Nazwa projektu: Simple Task API
Opis: REST API do zarządzania zadaniami, napisane w Node.js z Express i MongoDB.
Główne funkcje:
- Tworzenie, odczytywanie, aktualizacja i usuwanie zadań
- Filtrowanie zadań według statusu i priorytetów
- Prostą autoryzację użytkowników
```

```text
Stwórz prosty plik README.md dla tego projektu, zawierający sekcje: opis, instalacja, użycie, endpointy API.
```

## Odpowiedź i rezultat

Gotowy plik: [project-readme.md](project-readme.md). Zawiera wszystkie cztery wymagane sekcje. Nie udaje, że opisany w promptcie projekt został zaimplementowany; rozróżnia założenia dotyczące skryptów npm, pól .env i autoryzacji. Dokumentację trzeba zweryfikować z kodem, bo poprawnie wyglądające polecenie npm start nie zadziała bez odpowiedniego package.json. W tym zestawie realnie działający minimalny serwer jest w demo-node, bez MongoDB i auth; to inny, jawnie oznaczony przykład.
