def add(a:float, b:float) -> float:
    """Sum two numeric values."""
    return a + b

def subtract(a:float, b:float) -> float:
    """Subtract two numbers"""
    return a - b

def multiply(a:float, b:float) -> float:
    """Multiply two numbers"""
    return a * b

def divide(a:float, b:float) -> float:
    """Divide two numbers but raise ValueError when divided by 0"""
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b

print(divide(4, 2))