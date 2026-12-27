---
description: Rules for Python files
applyTo: '**/*.py'
---
- Write code that works on Python 3.9 and passes pycodestyle
- Use 4 spaces and lines of 79 characters at most
- Write a docstring for every module, class and function
- Prefer the standard library. Explain why before adding a dependency
- Catch specific exceptions, never a bare `except`
- Read secrets from environment variables, never write them in the code
