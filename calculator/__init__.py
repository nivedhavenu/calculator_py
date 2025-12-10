"""
Calculator package - A simple calculator implementation.
"""

from calculator.calculator import Calculator

__version__ = "0.1.0"

# Create a default calculator instance
_calc = Calculator()

# Expose functions directly for convenient use
def add(a: float, b: float) -> float:
    """Add two numbers."""
    return _calc.add(a, b)

def sub(a: float, b: float) -> float:
    """Subtract b from a."""
    return _calc.subtract(a, b)

def mul(a: float, b: float) -> float:
    """Multiply two numbers."""
    return _calc.multiply(a, b)

def div(a: float, b: float) -> float:
    """Divide a by b."""
    return _calc.divide(a, b)

# Also export the Calculator class for advanced usage
__all__ = ['Calculator', 'add', 'sub', 'mul', 'div']

