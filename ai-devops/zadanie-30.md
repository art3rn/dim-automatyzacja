# Zadanie 30: Podsumowanie nauki z AI

Asystent: ChatGPT Codex. Poniżej zapis promptów z ćwiczenia i przygotowanych odpowiedzi.

## Wejście / prompty

```text
Wykonałem serię 29 zadań związanych z wykorzystaniem AI w praktykach DevOps. Pomóż mi stworzyć podsumowanie, które zawiera:
- Kluczowe wnioski z pracy z AI
- Najmocniejsze i najsłabsze strony AI w kontekście DevOps
- 3-5 konkretnych scenariuszy, w których AI może najbardziej usprawnić moją pracę
- Wskazówki do efektywnego korzystania z AI w przyszłych projektach
```

## Odpowiedź i rezultat

Podsumowanie: [podsumowanie.md](podsumowanie.md). Zawiera wnioski z konkretnych ćwiczeń, mocne i słabe strony, pięć scenariuszy i wskazówki. Osobiste przemyślenia użytkownika nie zostały dopisane w jego imieniu.

# Podsumowanie nauki z AI w DevOps

To podsumowanie wyników wykonanych ćwiczeń przygotowane przez asystenta. Nie przypisuje użytkownikowi osobistych odczuć ani deklaracji, których nie podał.

## Kluczowe wnioski

Kontekst i sprawdzalne kryteria promptu ułatwiają ocenę odpowiedzi: wersja Node, port i pliki wejściowe zmniejszają liczbę domysłów. Rola eksperta może uporządkować odpowiedź, ale nie potwierdza poprawności. Porównanie rzeczywistych odpowiedzi dwóch modeli pokazało podobny rdzeń i różne akcenty; pojedyncza próba nie tworzy rankingu.

Najwięcej pracy kontrolnej wymagają granice: optymalizacja par nie może zgubić powtórzeń, regex nie może akceptować 256 ani końcowego newline, a backup nie może uznać samej udanej kompresji za udany eksport bazy. Komentarze i dokumentacja muszą opisywać rzeczywistą logikę, np. zwracanie null po błędzie, a nie wymyślać throws.

## Mocne i słabe strony

AI szybko przygotowuje szkielety skryptów, dokumentację, diagramy i propozycje testów. Pomaga przełożyć logi i metryki na hipotezy do sprawdzenia. Słabszą stroną jest uzupełnianie niepodanych wymagań, mylenie składni różnych wersji narzędzi oraz pomijanie semantyki danych podczas optymalizacji. Wygenerowany plik JCasC może być poprawnym YAML, a mimo to nie pasować do zestawu zainstalowanych pluginów.

## Pięć praktycznych zastosowań

1. Wstępna analiza logów i wybór następnych pomiarów, bez automatycznego wykonywania ryzykownych komend.
2. Przygotowanie testów oraz refaktoryzacja z porównaniem zachowania przed i po.
3. Generowanie szablonów pipeline z jawnymi wymaganiami dotyczącymi agentów i credentials.
4. Dokumentowanie API z oddzieleniem potwierdzonego kontraktu od propozycji.
5. Tworzenie tekstowych diagramów przepływu aktualizowanych wraz z kodem.

## Wskazówki na kolejne projekty

Podawaj wersje, środowisko, dane przykładowe i oczekiwany rezultat. Proś o założenia, ograniczenia i uzasadnienie istotnych decyzji. Sprawdzaj aktualną dokumentację producenta, uruchamiaj testy zachowania i zapisuj wyniki. Sekrety trzymaj poza repozytorium; publikuj tylko zaufane zmiany. Oceniaj model na reprezentatywnych zadaniach i nie zastępuj rzeczywistego pomiaru wiarygodnie brzmiącym opisem.

W tym zestawie zadanie 00 dostosowano do wskazanego repozytorium oraz dopuszczonego asystenta Codex. Zadanie 31 jest przygotowaną wiadomością do samodzielnego wysłania. Szablony infrastruktury są materiałem ćwiczeniowym, a nie potwierdzeniem wdrożenia produkcyjnego.
