const originalFindPairs = require('./find-pairs');
function findPairs(arr, targetSum) {
  // Szybka ścieżka dla dokładnej arytmetyki całkowitej. Inne wartości
  // zachowują oryginalną semantykę JS, w tym zaokrąglenia double.
  if (!Number.isSafeInteger(targetSum) || !arr.every(Number.isSafeInteger)) {
    return originalFindPairs(arr, targetSum);
  }
  const positions = new Map();
  arr.forEach((value, i) => {
    if (!positions.has(value)) positions.set(value, []);
    positions.get(value).push(i);
  });
  const cursors = new Map();
  const pairs = [];
  arr.forEach((value, i) => {
    const complement = targetSum - value;
    if (!Number.isSafeInteger(complement)) return;
    const indexes = positions.get(complement) || [];
    let start = cursors.get(complement) || 0;
    while (start < indexes.length && indexes[start] <= i) start++;
    cursors.set(complement, start);
    for (let k = start; k < indexes.length; k++) pairs.push([value, arr[indexes[k]]]);
  });
  return pairs;
}
module.exports = findPairs;
