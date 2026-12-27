# Benchmark Tasks

Three short Python tasks that cover different skills: text logic, file processing and a web endpoint. Each one is designed to be solved twice, first without AI and then with AI, using the rules in `setup_notes.md`.

| Task | Skill | Estimated time |
|---|---|---|
| 1 - Password Checker | Strings and conditions | 15 minutes |
| 2 - Sales Report | Files and dictionaries | 25 minutes |
| 3 - Contacts Endpoint | Web API with validation | 30 minutes |

## Task 1 - Password Checker
**Requirements**: Write a function `check_password(password)` that returns the list of rules the password does not follow. The rules are checked in this order:

1. `length`: it has at least 8 characters
2. `uppercase`: it has at least one uppercase letter
3. `lowercase`: it has at least one lowercase letter
4. `digit`: it has at least one digit
5. `spaces`: it does not have spaces

**Inputs**: A string.
**Outputs**: A list with the names of the failed rules. The list is empty if the password is valid.
**Acceptance Criteria**:
- `check_password("Secret123")` returns `[]`
- `check_password("abc")` returns `["length", "uppercase", "digit"]`
- `check_password("MY PASS 1")` returns `["lowercase", "spaces"]`
- `check_password("")` returns `["length", "uppercase", "lowercase", "digit"]`
- Raises a `TypeError` if the input is not a string

## Task 2 - Sales Report
**Requirements**: Write a function `sales_report(filename)` that reads a CSV file with the columns `product`, `quantity` and `price`, and calculates the total sales of each product (`quantity` multiplied by `price`). Rows with a value that is missing or not a number, or with a quantity or price of 0 or less, are ignored.

**Inputs**: The name of a CSV file. Example:

    product,quantity,price
    Mouse,3,10.00
    Keyboard,2,25.50
    Keyboard,1,25.50
    Monitor,two,150.00
    Cable,0,5.00

**Outputs**: A dictionary with the total of each product, rounded to 2 decimals and ordered from the highest to the lowest total.
**Acceptance Criteria**:
- The example file returns `{"Keyboard": 76.5, "Mouse": 30.0}`, in that order
- Repeated products are added together
- Invalid rows are ignored and do not stop the program
- A file with only the header returns `{}`
- A file that does not exist returns `{}`

## Task 3 - Contacts Endpoint
**Requirements**: Create a Flask application with the route `/contacts`. `POST` saves a contact after validating it, and `GET` returns all the contacts. The contacts are stored in memory, in a list.

**Inputs**: `POST` receives JSON `{name, email}`. `GET` does not need any data.
**Outputs**: `POST` returns the stored contact with its `id`. `GET` returns the list of contacts. Errors return JSON `{error}` with a message.
**Acceptance Criteria**:
- `POST` returns 201 and the contact with a unique `id` on success
- `POST` returns 400 if the body is not valid JSON
- `POST` returns 400 if `name` is missing or empty
- `POST` returns 400 if `email` is missing or does not contain `@`
- `POST` returns 409 if the email already exists
- `GET` returns 200 and all the contacts, or `[]` if there are none
