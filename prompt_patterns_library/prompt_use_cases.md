# Prompt Use Cases

## Code Quality
- **Code Review**
  - **Goal**: Find errors and security problems before a commit
  - **Input**: Source code in [LANGUAGE]
  - **Output**: List of problems with a suggested fix

- **Refactoring**
  - **Goal**: Make the code easier to read without changing its behavior
  - **Input**: Source function in [LANGUAGE]
  - **Output**: Improved code + explanation

- **Style Enforcement**
  - **Goal**: Follow one style guide in the whole project
  - **Input**: Code block and [STYLE GUIDE]
  - **Output**: Rewritten code with consistent style

## Debugging
- **Error Explanation**
  - **Goal**: Understand an error message and find its cause
  - **Input**: Code and complete error message
  - **Output**: Cause and suggested fix

- **Wrong Result Investigation**
  - **Goal**: Find a bug when the code runs but the result is wrong
  - **Input**: Code, [EXPECTED RESULT] and [ACTUAL RESULT]
  - **Output**: Possible causes and how to check each one

## Testing
- **Unit Test Generation**
  - **Goal**: Verify that a function works as expected
  - **Input**: Function and [TEST TOOL]
  - **Output**: Test file

- **Edge Case Discovery**
  - **Goal**: Find unusual inputs that can break the code
  - **Input**: Function and the type of data it accepts
  - **Output**: List of inputs with the expected results

## Documentation
- **Function Documentation**
  - **Goal**: Explain what each function receives and returns
  - **Input**: Code without comments
  - **Output**: Same code with docstrings or JSDoc

- **README Generation**
  - **Goal**: Help a new person to install and use the project
  - **Input**: List of files and purpose of the project
  - **Output**: `README.md` file

- **Code Explanation**
  - **Goal**: Understand code written by another person
  - **Input**: Code in [LANGUAGE]
  - **Output**: Explanation in plain English
