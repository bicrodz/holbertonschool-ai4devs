# Prompt Use Cases

## Code Quality
- **Code Review**
  - **Goal**: Find errors and security problems before a commit
  - **Input**: Source code in [LANGUAGE]
  - **Expected output**: List of problems with a suggested fix

- **Refactoring**
  - **Goal**: Make the code easier to read without changing its behavior
  - **Input**: Source function in [LANGUAGE]
  - **Expected output**: Improved code + explanation

- **Style Enforcement**
  - **Goal**: Follow one style guide in the whole project
  - **Input**: Code block and [STYLE GUIDE]
  - **Expected output**: Rewritten code with consistent style

## Debugging
- **Error Explanation**
  - **Goal**: Understand an error message and find its cause
  - **Input**: Code and complete error message
  - **Expected output**: Cause and suggested fix

- **Wrong Result Investigation**
  - **Goal**: Find a bug when the code runs but the result is wrong
  - **Input**: Code, [EXPECTED RESULT] and [ACTUAL RESULT]
  - **Expected output**: Possible causes and how to check each one

- **Fix Comparison**
  - **Goal**: Choose the best fix when there is more than one
  - **Input**: Code with the bug and its cause
  - **Expected output**: Two or three fixes with advantages and disadvantages

## Testing
- **Unit Test Generation**
  - **Goal**: Verify that a function works as expected
  - **Input**: Function and [TEST TOOL]
  - **Expected output**: Test file

- **Edge Case Discovery**
  - **Goal**: Find unusual inputs that can break the code
  - **Input**: Function and the type of data it accepts
  - **Expected output**: List of inputs with the expected results

- **Test Data Generation**
  - **Goal**: Get realistic data to test the code
  - **Input**: Data structure and [NUMBER OF RECORDS]
  - **Expected output**: Valid and invalid sample records

## Documentation
- **Function Documentation**
  - **Goal**: Explain what each function receives and returns
  - **Input**: Code without comments
  - **Expected output**: Same code with docstrings or JSDoc

- **README Generation**
  - **Goal**: Help a new person to install and use the project
  - **Input**: List of files and purpose of the project
  - **Expected output**: `README.md` file

- **Code Explanation**
  - **Goal**: Understand code written by another person
  - **Input**: Code in [LANGUAGE]
  - **Expected output**: Explanation in plain English
