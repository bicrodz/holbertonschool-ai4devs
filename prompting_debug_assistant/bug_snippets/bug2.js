function topScores(scores, count) {
  const sorted = scores.slice().sort();
  sorted.reverse();
  return sorted.slice(0, count);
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
