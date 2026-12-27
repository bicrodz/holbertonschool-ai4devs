# Bug Descriptions

## Bug 1 – bug1.py
**Intended Behavior**: `moving_average(values, window)` returns the average of every consecutive group of `window` values. For 6 temperatures and a window of 3 it should return 4 averages.  
**Issue Type**: Off-by-one error (loop logic).  
**Notes**: The loop stops one iteration early, so the last window is never processed. The function returns 3 averages instead of 4.

## Bug 2 – bug2.js
**Intended Behavior**: `topScores(scores, count)` returns the `count` highest scores, from the highest to the lowest. For the sample data it should return `[ 100, 100, 95 ]`.  
**Issue Type**: Misuse of a library function (data types).  
**Notes**: `Array.prototype.sort()` without a compare function sorts the values as strings, so `"9"` is placed after `"88"`. The output is `[ 95, 9, 88 ]` and the average is wrong too.

## Bug 3 – bug3.c
**Intended Behavior**: `sum_array` adds up every element of an integer array. For `{10, 20, 30, 40, 50}` it should return `150`.  
**Issue Type**: Misuse of data types (an array passed to a function decays into a pointer).  
**Notes**: `sizeof(numbers)` returns the size of a pointer, not of the array, so `length` is wrong. On a 64-bit system only 2 elements are added and the result is `30`. The compiler warns with `-Wsizeof-array-argument`.

## Bug 4 – bug4.py
**Intended Behavior**: Print the average grade of every student in a dictionary of `name: list of grades`.  
**Issue Type**: Runtime exception (`ZeroDivisionError`).  
**Notes**: Marta has an empty list of grades, so `len(grades)` is 0. The program prints Ana and Luis and then crashes with `ZeroDivisionError: division by zero`.

## Bug 5 – bug5.js
**Intended Behavior**: `findHottest(cities)` returns the city with the highest temperature. For the sample data it should return Reykjavik.  
**Issue Type**: Logical error (wrong initial value).  
**Notes**: The initial `hottest` starts with `temp: 0`, so no city with a negative temperature can win the comparison. The function returns the initial object and prints `null` as the name.

## Bug 6 – bug6.py
**Intended Behavior**: `count_vowels(text)` returns the number of vowels in a text, and `main` prints every word with its count.  
**Issue Type**: Syntax error.  
**Notes**: The `for` statement is missing the colon at the end of the line. Python stops before running anything with a `SyntaxError` (`invalid syntax` on Python 3.9, `expected ':'` on Python 3.10+).
