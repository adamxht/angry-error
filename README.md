# Angry Errors
Just a fun repo for killing time. Override python's built in error classes to print angrier error messages so you will make less mistakes and improve as a programmer.

## Setup
1. Clone this repo
2. Inside the root directory, run `pip install -e .`

## Examples:

### AttributeError example
```python
import angry_error
getattr(None, "foo")
# Output: Bro??? AttributeError: 'NoneType' object has no attribute 'foo'
```

### NameError example
```python
import angry_error
print(a)
# Output: Do you have dementia? NameError: name 'a' is not defined
```

### TypeError example
```python
import angry_error
1 + "a"
# Output: Are you blind? TypeError: unsupported operand type(s) for +: 'int' and 'str'
```

### ValueError example
```python
import angry_error
int("abc")
# Output: GO BACK TO KINDERGARTEN! ValueError: invalid literal for int() with base 10: 'abc'
```

