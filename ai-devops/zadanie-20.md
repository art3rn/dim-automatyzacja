# Zadanie 20: Generowanie wyrażeń regularnych

Asystent: ChatGPT Codex. Poniżej zapis promptów z ćwiczenia i przygotowanych odpowiedzi.

## Wejście / prompty

```text
Potrzebuję wyrażenia regularnego, które waliduje format adresu IPv4 (np. 192.168.1.1).
```

```text
Wyjaśnij, jak działa to wyrażenie regularne i przetestuj je na kilku przykładach (poprawnych i niepoprawnych).
```

## Odpowiedź i rezultat

Implementacja: [ipv4-validator.js](ipv4-validator.js). Oktet to `25[0-5]` (250–255), `2[0-4][0-9]` (200–249), `1[0-9]{2}` (100–199) albo `[1-9]?[0-9]` (0–99 bez wiodących zer). Trzy oktety z dosłowną kropką plus czwarty dają pełny adres.

```javascript
const octet = '(?:25[0-5]|2[0-4][0-9]|1[0-9]{2}|[1-9]?[0-9])';
// (?![\s\S]) oznacza rzeczywisty koniec tekstu, również przed końcowym LF.
const ipv4 = new RegExp(`^(?:${octet}\\.){3}${octet}(?![\\s\\S])`);
function isValidIPv4(text) {
  return typeof text === 'string' && ipv4.test(text);
}
module.exports = isValidIPv4;
```

`^` wymusza początek, a `(?![\s\S])` koniec tekstu. To jawny zapis ścisłego końca wejścia. W JavaScript bez flagi m zwykłe `$` również odrzuca końcowy newline; negatywne wyprzedzenie wybrano jako czytelne sprawdzenie braku dalszych znaków.

| Wejście | Wynik |
|---|---|
| 192.168.1.1, 0.0.0.0, 255.255.255.255 | true |
| 256.1.1.1, 1.2.3, 1.2.3.4.5 | false |
| 01.2.3.4, spacja przed adresem, newline na końcu | false |

Walidacja formatu nie sprawdza osiągalności, przydzielenia hosta ani tego, czy adres nadaje się do połączenia w konkretnej sieci.
