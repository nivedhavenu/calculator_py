# Calculator

A simple Python calculator implementation.

## Project Structure

```
calculator_py/
├── calculator/          # Main package
│   ├── __init__.py
│   └── calculator.py    # Calculator implementation
├── tests/               # Unit tests
│   ├── __init__.py
│   └── test_calculator.py
├── main.py              # Entry point
├── requirements.txt     # Dependencies
└── README.md           # This file
```

## Installation

1. Create a virtual environment:
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Available Functions

The calculator provides the following functions:
- `add(a, b)` - Add two numbers
- `sub(a, b)` - Subtract b from a
- `mul(a, b)` - Multiply two numbers
- `div(a, b)` - Divide a by b (raises ValueError if b is 0)

## Usage

### Running the Application

Run the main application:
```bash
python3 main.py
```

### Using in Python Shell

Import and use the calculator functions directly:

```python
python3
>>> from calculator import add, sub, mul, div
>>> add(5, 3)
8
>>> sub(10, 3)
7
>>> mul(4, 7)
28
>>> div(15, 3)
5.0
```

Or import all functions at once:
```python
>>> from calculator import *
>>> add(5, 3)
8
>>> mul(4, 7)
28
```

### Using the Calculator Class

For more advanced usage, you can also use the Calculator class directly:

```python
>>> from calculator import Calculator
>>> calc = Calculator()
>>> calc.add(5, 3)
8
>>> calc.multiply(4, 7)
28
```

### Running Tests

Run tests:
```bash
python3 -m unittest discover tests
```

## License

MIT
