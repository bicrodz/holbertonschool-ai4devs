function findHottest(cities) {
  let hottest = { name: null, temp: 0 };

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
