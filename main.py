"""
Main entry point for the calculator application.
"""

from calculator.calculator import Calculator


def main():
    """Main function to run the calculator."""
    calc = Calculator()
    print("Calculator initialized")
    # Add your main application logic here
    print(calc.add(1, 2))

if __name__ == "__main__":
    main()

