---
name: code-review
description: Review the selected code without changing it
agent: ask
argument-hint: '[optional focus]'
---
Review this code: ${selection}

Check these points in order:
1. Correctness: does it do what its name and comments say?
2. Security: secrets in the code, inputs without validation, unsafe queries
3. Edge cases: empty values, zero, negative numbers, missing files
4. Readability: names, repeated code, missing docstrings

For each problem give the line, the severity (high, medium or low), the reason and a small fix. Say which problems you are not sure about. If there are no problems, say so. Do not rewrite the whole code.
