# Zadanie 15: Refaktoryzacja prostej funkcji

Asystent: ChatGPT Codex. Poniżej zapis promptów z ćwiczenia i przygotowanych odpowiedzi.

## Wejście / prompty

```text

function getEnvironmentConfig(env) {
  if (env === 'development') {
    return {
      apiUrl: 'http://localhost:3000/api',
      debug: true,
      timeout: 5000
    };
  } else if (env === 'testing') {
    return {
      apiUrl: 'http://test-server:3000/api',
      debug: true,
      timeout: 5000
    };
  } else if (env === 'staging') {
    return {
      apiUrl: 'https://staging.example.com/api',
      debug: false,
      timeout: 10000
    };
  } else if (env === 'production') {
    return {
      apiUrl: 'https://api.example.com',
      debug: false,
      timeout: 15000
    };
  } else {
    return {
      apiUrl: 'http://localhost:3000/api',
      debug: true,
      timeout: 5000
    };
  }
}
```

```text
Zrefaktoryzuj tę funkcję, aby była bardziej czytelna i łatwiejsza w utrzymaniu.
```

## Odpowiedź i rezultat

Oryginał: [config.js](config.js); refaktoryzacja: [config-refactored.js](config-refactored.js).

Mapa środowisk zastępuje łańcuch if/else. Nieznane środowisko nadal wybiera development. `Map` zapobiega traktowaniu odziedziczonych nazw, takich jak `toString`, jako konfiguracji. Zwracana jest kopia obiektu, więc modyfikacja wyniku jednego wywołania nie zmienia następnych; oryginał też tworzył nowy obiekt. Rozwinięcie jest płytkie, co wystarcza dla obecnych prymitywnych pól.

Nie zmieniono adresów, debug ani timeout. Test porównuje oba warianty dla wszystkich środowisk i nieznanych wartości oraz sprawdza brak mutacji.

```javascript
const configurations = new Map([
  ['development', {apiUrl: 'http://localhost:3000/api', debug: true, timeout: 5000}],
  ['testing', {apiUrl: 'http://test-server:3000/api', debug: true, timeout: 5000}],
  ['staging', {apiUrl: 'https://staging.example.com/api', debug: false, timeout: 10000}],
  ['production', {apiUrl: 'https://api.example.com', debug: false, timeout: 15000}]
]);
function getEnvironmentConfig(env) {
  return {...(configurations.get(env) || configurations.get('development'))};
}
module.exports = getEnvironmentConfig;
```
