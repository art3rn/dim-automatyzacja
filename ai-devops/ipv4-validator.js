const octet = '(?:25[0-5]|2[0-4][0-9]|1[0-9]{2}|[1-9]?[0-9])';
// Negatywne wyprzedzenie na końcu wymaga braku dalszych znaków.
const ipv4 = new RegExp(`^(?:${octet}\\.){3}${octet}(?![\\s\\S])`);
function isValidIPv4(text) {
  return typeof text === 'string' && ipv4.test(text);
}
module.exports = isValidIPv4;
