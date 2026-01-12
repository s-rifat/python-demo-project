# Exception Handling Demo Package

This package contains comprehensive examples of exception handling in Python.

## Files

- **basic_exceptions.py** - Common built-in exceptions (ZeroDivisionError, FileNotFoundError, IndexError, etc.)
- **custom_exceptions.py** - Creating and using custom exceptions
- **exception_demo.py** - Advanced topics (exception hierarchy, finally blocks, exception chaining)

## Usage Examples

### Basic Exceptions

```python
from src.exception_handling.basic_exceptions import divide_numbers, file_handling_demo

# Handle division by zero
result = divide_numbers(10, 0)  # Returns None, prints error

# Handle file errors
content = file_handling_demo("myfile.txt")
```

### Custom Exceptions

```python
from src.exception_handling.custom_exceptions import validate_age, AgeError

try:
    validate_age(25)  # Valid
except AgeError as e:
    print(f"Error: {e}")
```

### Advanced Exception Handling

```python
from src.exception_handling.exception_demo import multiple_exceptions_demo

# Handle multiple possible exceptions
multiple_exceptions_demo("10", 2, 2)
```

## Running Demos

Run individual demo files:

```powershell
python -m src.exception_handling.basic_exceptions
python -m src.exception_handling.custom_exceptions
python -m src.exception_handling.exception_demo
```

## Running Tests

```powershell
pytest tests/test_exception_handling.py
```
