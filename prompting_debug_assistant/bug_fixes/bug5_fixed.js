const assert = require('assert');

function findHottest(cities) {
  let hottest = { name: null, temp: -Infinity };

  for (const city of cities) {
    if (city.temp > hottest.temp) {
      hottest = city;
    }
  }

  return hottest;
}

const winterCities = [
  { name: 'Oslo', temp: -4 },
  { name: 'Helsinki', temp: -9 },
  { name: 'Reykjavik', temp: -2 },
];

const result = findHottest(winterCities);
console.log('Hottest city:', result.name);
console.log('Expected: Reykjavik');

assert.strictEqual(result.name, 'Reykjavik');
assert.strictEqual(findHottest([{ name: 'Rome', temp: 30 }, { name: 'Oslo', temp: -4 }]).name, 'Rome');
assert.strictEqual(findHottest([{ name: 'Quito', temp: 0 }]).name, 'Quito');
assert.strictEqual(findHottest([]).name, null);
console.log('All tests passed');
