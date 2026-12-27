# Fix Validation

Every fixed file runs its own assertions when it is executed. Commands used:

    python3 bug1_fixed.py
    node bug2_fixed.js
    cc -Wall -Wextra -pedantic bug3_fixed.c -o bug3_fixed && ./bug3_fixed
    python3 bug4_fixed.py
    node bug5_fixed.js
    python3 bug6_fixed.py

Sanity check: when a fix is reverted (for example the `+ 1` in `bug1_fixed.py` or the comparator in `bug2_fixed.js`), the assertions fail, so the tests do detect the original bugs.

**Manual tweaks beyond the AI suggestions**: None. Every file uses the fix suggested by the AI in `ai_debug_log.md`. Assertions were added to test it.

## Bug 1 – bug1_fixed.py
- **Input**: [20, 22, 21, 25, 27, 26], window=3  
- **Expected Output**: 4 averages, [21.0, 22.67, 24.33, 26.0]  
- **Actual Output**: [21.0, 22.666666666666668, 24.333333333333332, 26.0] ✅
- **Input**: [1, 2, 3], window=3  
- **Expected Output**: [2.0]  
- **Actual Output**: [2.0] ✅
- **Input**: [1, 2, 3], window=4 / window=0 / [] with window=1  
- **Expected Output**: []  
- **Actual Output**: [] ✅

## Bug 2 – bug2_fixed.js
- **Input**: [95, 100, 7, 88, 9, 100, 61], count=3  
- **Expected Output**: [ 100, 100, 95 ]  
- **Actual Output**: [ 100, 100, 95 ] ✅
- **Input**: average of the top 3  
- **Expected Output**: 98.33  
- **Actual Output**: 98.33333333333333 ✅
- **Input**: [9, 10], count=1  
- **Expected Output**: [10]  
- **Actual Output**: [10] ✅
- **Input**: [5], count=3  
- **Expected Output**: [5]  
- **Actual Output**: [5] ✅
- **Input**: the original `scores` array after the call  
- **Expected Output**: unchanged  
- **Actual Output**: unchanged ✅

## Bug 3 – bug3_fixed.c
- **Input**: {10, 20, 30, 40, 50}, length=5  
- **Expected Output**: 150  
- **Actual Output**: Sum: 150 ✅
- **Input**: {7}, length=1  
- **Expected Output**: 7  
- **Actual Output**: 7 ✅
- **Input**: {-5, 5, 10}, length=3  
- **Expected Output**: 10  
- **Actual Output**: 10 ✅
- **Input**: {10, 20, 30, 40, 50}, length=0  
- **Expected Output**: 0  
- **Actual Output**: 0 ✅
- **Compiler**: no warnings with `-Wall -Wextra -pedantic` ✅

## Bug 4 – bug4_fixed.py
- **Input**: students with Ana [90, 85, 100], Luis [70, 65, 80], Marta []  
- **Expected Output**: Ana: 91.7 / Luis: 71.7 / Marta: N/A, with no crash  
- **Actual Output**: Ana: 91.7 / Luis: 71.7 / Marta: N/A ✅
- **Input**: average_grade([])  
- **Expected Output**: None  
- **Actual Output**: None ✅
- **Input**: average_grade([100])  
- **Expected Output**: 100  
- **Actual Output**: 100 ✅

## Bug 5 – bug5_fixed.js
- **Input**: Oslo -4, Helsinki -9, Reykjavik -2  
- **Expected Output**: Reykjavik  
- **Actual Output**: Reykjavik ✅
- **Input**: Rome 30, Oslo -4  
- **Expected Output**: Rome  
- **Actual Output**: Rome ✅
- **Input**: only Quito with temp 0  
- **Expected Output**: Quito  
- **Actual Output**: Quito ✅
- **Input**: an empty array  
- **Expected Output**: name is null  
- **Actual Output**: name is null ✅ (known limitation: the function returns the placeholder object, so the caller must check for it)

## Bug 6 – bug6_fixed.py
- **Input**: "python"  
- **Expected Output**: 1  
- **Actual Output**: python 1 ✅
- **Input**: "debugging"  
- **Expected Output**: 3  
- **Actual Output**: debugging 3 ✅
- **Input**: "assistant"  
- **Expected Output**: 3  
- **Actual Output**: assistant 3 ✅
- **Input**: "", "AEIOU", "rhythm"  
- **Expected Output**: 0, 5, 0  
- **Actual Output**: 0, 5, 0 ✅

## Summary

| Bug | File | Tests | Result |
|---|---|---|---|
| 1 | bug1_fixed.py | 6 | All passed ✅ |
| 2 | bug2_fixed.js | 5 | All passed ✅ |
| 3 | bug3_fixed.c | 4 | All passed ✅ |
| 4 | bug4_fixed.py | 4 | All passed ✅ |
| 5 | bug5_fixed.js | 4 | All passed ✅ |
| 6 | bug6_fixed.py | 6 | All passed ✅ |
