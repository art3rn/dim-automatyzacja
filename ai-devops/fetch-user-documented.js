/**
 * Pobiera dane użytkownika i przekształca datę ostatniego logowania.
 * @param {string|number} userId Identyfikator użytkownika.
 * @returns {Promise<{name: string, email: string, lastLogin: Date}|null>}
 *   Dane użytkownika albo null po błędzie HTTP, sieci lub dekodowania JSON.
 * @example
 * const user = await fetchUserData(42);
 * if (user) console.log(user.name);
 * @description Wymaga globalnego fetch. Błędy są logowane i przechwytywane;
 * funkcja nie odrzuca Promise z powodu błędu pobierania. Nie waliduje schematu
 * odpowiedzi; niepoprawny timestamp może utworzyć Invalid Date.
 */
function fetchUserData(userId) {
  return fetch(`https://api.example.com/users/${userId}`)
    .then(response => {
      if (!response.ok) {
        throw new Error(`HTTP error! status: ${response.status}`);
      }
      return response.json();
    })
    .then(data => {
      return {
        name: data.name,
        email: data.email,
        lastLogin: new Date(data.lastLoginTimestamp)
      };
    })
    .catch(error => {
      console.error('Fetch error:', error);
      return null;
    });
}
module.exports = fetchUserData;
