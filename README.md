# CLI Calculator

A simple command-line calculator built in Python. Supports chained arithmetic operations on a running total, with reset and quit functionality and graceful error handling.

## Features

- Basic operations: addition, subtraction, multiplication, division
- Chained calculations — keep applying operations to a running total instead of starting over each time
- Reset (`r`) to start a new calculation without restarting the program
- Quit (`q`) available at any prompt
- Handles invalid input (non-numeric values) and division by zero without crashing

## Demo

```
Chained Calculator (type 'q' to quit, 'r' to reset)

Enter a starting number (or 'q' to quit): 10
Current value: 10.0
Enter operator (+, -, *, /), 'r' to reset, or 'q' to quit: +
Enter next number: 5
Current value: 15.0
Enter operator (+, -, *, /), 'r' to reset, or 'q' to quit: /
Enter next number: 2
Current value: 7.5
Enter operator (+, -, *, /), 'r' to reset, or 'q' to quit: q
Goodbye!
```

## Requirements

No external dependencies — uses only the Python standard library.

- Python 3.6+

## Usage

```bash
python calculator.py
```

Follow the on-screen prompts. Enter a starting number, then an operator and a value to apply it to the running total. Type `r` at any operator prompt to reset, or `q` at any prompt to quit.

## What I learned

Building this project helped me practice:

- Control flow with nested loops (`while`)
- Exception handling with `try`/`except` for `ValueError` and `ZeroDivisionError`
- Designing simple CLI interaction flows
- Writing clean, guarded entry points with `if __name__ == "__main__":`

## Possible future improvements

- Support for more operations (exponents, modulo, square root)
- Support for full expressions in one line (e.g. `5 + 3 * 2`)
- Unit tests using `pytest`
