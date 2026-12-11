# Wykonanie ćwiczeń Automatyzacja

Zadanie 1 pominięto na polecenie użytkownika.

Zadania 2–15: implementacja i testy zachowania, 14/14 PASS. Początkowa próba bez kodu: 14/14 FAIL. W trakcie wykryto i naprawiono interpolację size() w logach oraz użycie BigDecimal zamiast double w szeregu harmonicznym; te same testy potwierdziły poprawki.

Dane do prób plikowych są kopiowane do katalogów tymczasowych. Testy nie modyfikują wejść w repozytorium. Runtime Groovy 5.0.3 zweryfikowano sumą SHA-512 z Maven Central.

Końcowy niezależny przegląd: bez usterek krytycznych. Dwa wskazania poprawiono: zadanie 3 — pojedynczy wiersz oraz oddzielny wariant --join; zadanie 8 — brak pliku podanego argumentem jest błędem. Obie regresje potwierdzono RED→GREEN, następnie 14/14 testów PASS. Zapisano 42 rzeczywiste uruchomienia. Skrypt zadania 2 uruchomiono w IntelliJ (Groovy, SDK 25) z exit code 0. Poprawiono generator konfiguracji na podstawie konfiguracji zapisanej przez IDE.
