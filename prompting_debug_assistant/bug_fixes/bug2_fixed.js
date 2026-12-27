const assert = require('assert');

function topScores(scores, count) {
  return scores.slice().sort((a, b) => b - a).slice(0, count);
}

function average(numbers) {
  let total = 0;
  for (const number of numbers) {
    total += number;
  }
  return total / numbers.length;
}

const scores = [95, 100, 7, 88, 9, 100, 61];
const best = topScores(scores, 3);

console.log('Top 3 scores:', best);
console.log('Expected: [ 100, 100, 95 ]');
console.log('Average of the top 3:', average(best));

assert.deepStrictEqual(best, [100, 100, 95]);
assert.ok(Math.abs(average(best) - 98.3333333333) < 1e-9);
assert.deepStrictEqual(topScores([9, 10], 1), [10]);
assert.deepStrictEqual(topScores([5], 3), [5]);
assert.deepStrictEqual(scores, [95, 100, 7, 88, 9, 100, 61]);
console.log('All tests passed');
