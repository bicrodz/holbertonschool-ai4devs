# Bug Reports

**AI-generated**: the snippets, diagnoses, fixes, assertions and the draft of these reports (Claude, by Anthropic).
**Manual**: the fixed files were run on macOS (Python 3.9, Node 26, clang) to confirm the results. No manual edits to the code were needed.

## Bug Report – bug1.py
- **File**: `bug_snippets/bug1.py`, fixed in `bug_fixes/bug1_fixed.py`
- **Summary**: Off-by-one error. `moving_average` returned 3 averages instead of 4.
- **Root Cause**: `range(len(values) - window)` stops one position early, so the last window is never processed.
- **Resolution**:
  - Before: `for start in range(len(values) - window):`
  - After: `for start in range(len(values) - window + 1):`
  - AI suggestion: add `+ 1` to the range. Manual edits: none.
- **Lesson Learned**: A list of `n` items has `n - window + 1` windows. Testing with `window == len(values)` exposes this error right away.

## Bug Report – bug2.js
- **File**: `bug_snippets/bug2.js`, fixed in `bug_fixes/bug2_fixed.js`
- **Summary**: Misuse of a library function. The top 3 scores were `[ 95, 9, 88 ]` instead of `[ 100, 100, 95 ]`.
- **Root Cause**: `sort()` without a compare function converts the numbers to strings and sorts them as text.
- **Resolution**:
  - Before: `scores.slice().sort()` followed by `sorted.reverse()`
  - After: `scores.slice().sort((a, b) => b - a)`
  - AI suggestion: use a numeric comparator. Manual edits: none.
- **Lesson Learned**: Always pass a comparator when sorting numbers in JavaScript, and test with numbers that have a different amount of digits.

## Bug Report – bug3.c
- **File**: `bug_snippets/bug3.c`, fixed in `bug_fixes/bug3_fixed.c`
- **Summary**: Misuse of data types. The sum was `30` instead of `150`.
- **Root Cause**: An array parameter decays into a pointer, so `sizeof(numbers)` is the size of a pointer (8 bytes) and only 2 elements are added.
- **Resolution**:
  - Before: `int sum_array(int numbers[])`, with the length calculated inside the function
  - After: `int sum_array(int numbers[], int length)`, with the length calculated where the array is declared
  - AI suggestion: pass the length as a parameter. Manual edits: none.
- **Lesson Learned**: A C function cannot know the size of an array it receives. Compiler warnings such as `-Wsizeof-array-argument` point to real bugs.

## Bug Report – bug4.py
- **File**: `bug_snippets/bug4.py`, fixed in `bug_fixes/bug4_fixed.py`
- **Summary**: Runtime exception. The program crashed with `ZeroDivisionError` on a student without grades.
- **Root Cause**: `len(grades)` is `0` for an empty list, and the function divides by it.
- **Resolution**:
  - Before: `return sum(grades) / len(grades)`
  - After: `if not grades: return None` before the division, and `report` prints `N/A`
  - AI suggestion: guard the empty list. Returning `0` was tested and rejected because it looks like a real grade. Manual edits: none.
- **Lesson Learned**: Stopping the crash is not enough. The value returned for "no data" must not be confused with a valid result.

## Bug Report – bug5.js
- **File**: `bug_snippets/bug5.js`, fixed in `bug_fixes/bug5_fixed.js`
- **Summary**: Logical error. The hottest city was `null` instead of Reykjavik.
- **Root Cause**: The search started with `temp: 0`, and no negative temperature is greater than `0`.
- **Resolution**:
  - Before: `let hottest = { name: null, temp: 0 };`
  - After: `let hottest = { name: null, temp: -Infinity };`
  - AI suggestion: start from the lowest possible value. Manual edits: none.
- **Lesson Learned**: The initial value of a maximum must be lower than any possible input. Logical errors give no error message, so tests need an expected value.

## Bug Report – bug6.py
- **File**: `bug_snippets/bug6.py`, fixed in `bug_fixes/bug6_fixed.py`
- **Summary**: Syntax error. The program did not start.
- **Root Cause**: The colon is missing at the end of the `for` line.
- **Resolution**:
  - Before: `for letter in text`
  - After: `for letter in text:`
  - AI suggestion: add the colon. Manual edits: none.
- **Lesson Learned**: Python shows the line and position of a syntax error. The message changes between versions (`invalid syntax` on 3.9, `expected ':'` on 3.10+), so the position is the best clue.
