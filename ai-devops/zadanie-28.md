# Zadanie 28: Skrypt do zarządzania zadaniami Jenkins

Asystent: ChatGPT Codex. Poniżej zapis promptów z ćwiczenia i przygotowanych odpowiedzi.

## Wejście / prompty

```text
Napisz skrypt w Pythonie, który używa Jenkins API do:
- listowania wszystkich zadań (jobs)
- sprawdzania statusu ostatnich buildów
- uruchamiania wybranego zadania

Uwzględnij obsługę autoryzacji i obsługę błędów.
```

```text
Wyjaśnij, jak działa ten skrypt i jakich bibliotek używa do komunikacji z Jenkins API. Podaj również przykładowe polecenia, jak używać tego skryptu.
```

## Odpowiedź i rezultat

Skrypt [jenkins-manager.py](jenkins-manager.py) używa wyłącznie biblioteki standardowej Pythona 3.9+: argparse do CLI, urllib do HTTP i kodowania URL, base64 do Basic Auth oraz json do odpowiedzi. Nie wymaga pip.

```sh
export JENKINS_URL='http://localhost:8080'
# Ustaw lokalnie JENKINS_USER i JENKINS_TOKEN; nie wpisuj tokenu do repo.
python3 jenkins-manager.py list
python3 jenkins-manager.py status 'Folder/Job'
python3 jenkins-manager.py build 'Folder/Job'
python3 jenkins-manager.py build 'Folder/Job' --param MODE=test
```

Listowanie przechodzi przez foldery i multibranch; API zwraca tylko zadania widoczne dla konta. Status używa lastBuild, rozróżnia brak buildów i trwający build (`result: null`, `building: true`). Build wysyła POST na build albo buildWithParameters, a wynik Location wskazuje kolejkę — nie oznacza jeszcze sukcesu builda. Parametry i każdy segment nazwy są kodowane osobno.

Autoryzacja jest opcjonalna do anonimowego odczytu, ale user i token trzeba ustawiać razem. Użyj tokenu API, nie hasła; współczesny Jenkins zwalnia żądania z tokenem API z crumb. Dla innych metod auth trzeba dodać obsługę crumb/cookie; ten klient jej nie deklaruje. 401/403/404 i błędy sieci są raportowane kodem 1, tokeny nie są wypisywane. Przekierowania są wyłączone, aby nie wysłać Authorization do innego miejsca. Dla zdalnego serwera używaj HTTPS; lokalny HTTP jest przykładem na loopback.

Testy stawiają lokalny kontrolowany serwer HTTP i sprawdzają także znaki specjalne w nazwach, parametry oraz odmowę przekierowania. Nie uruchamiają Twoich istniejących zadań. [Jenkins Remote Access API](https://www.jenkins.io/doc/book/using/remote-access-api/).
