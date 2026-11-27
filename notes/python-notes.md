# Python notes

Key concepts, syntax and traps, in my own words. One section per day.

---

## Day 1 — m01 basics (Fri Nov 27)

### 1. Working environment

```bash
cd ~/python-foundations && source .venv/bin/activate   # ALWAYS first; prompt shows (.venv)
python file.py                                          # run a script
python                                                  # open the REPL (exit() to leave)
ruff format path && ruff check . && mypy path           # quality routine before every commit
ruff check --fix .                                      # let ruff fix what it can ([*] = fixable)
```

- No `(.venv)` in the prompt → `ruff`, `mypy`, `python` "not found". Activate, never `sudo install`.
- Output doesn't match the code? Check the file is **saved** (VS Code tab shows ● when unsaved). Auto Save: on.

### 2. Types and conversions

| Type | Example | Notes |
|---|---|---|
| `int` | `42`, `-7` | whole numbers, exact, no size limit |
| `float` | `3.5`, `2.0` | binary → small errors: `0.1 + 0.2 == 0.30000000000000004` |
| `str` | `"hi"` | text, **immutable** |
| `bool` | `True`, `False` | capital letter |
| `None` | `None` | "no value" |
| `Decimal` | `Decimal("19.99")` | exact decimals → **money** |

**The type's name used as a function converts to that type:**

```python
int("20")          # 20
int(3.9)           # 3      truncates toward zero, does NOT round
int(-3.9)          # -3     (toward zero)
int("3.9")         # ValueError — a str with a point is not a valid int
float("98.6")      # 98.6
str(42)            # "42"
Decimal("0.1")     # exact 0.1
```

- `input()` **always returns a `str`**, even if the user types digits → convert it: `float(input("Temperature: "))`.
- Clean user text before comparing: `input("Unit: ").strip().upper()` → `" f "` becomes `"F"`.
- `str` methods return a **new** string; the original never changes (immutable).

### 3. Arithmetic operators

```python
7 / 2      # 3.5   / ALWAYS returns float (10 / 2 → 5.0)
7 // 2     # 3     floor division: rounds DOWN, toward −∞
7 % 2      # 1     remainder
2 ** 10    # 1024  power
-17 // 5   # -4    (−3.4 floored → −4, not −3)
-17 % 5    # 3     result takes the sign of the divisor
```

- Invariant, always true: `(a // b) * b + a % b == a`
- `//` is not "closest": `23 // 4` is `5` (5.75 rounded down).
- Even number: `n % 2 == 0` (one expression gives True or False).
- Spaces around operators (PEP 8): `n % 2 == 0`, not `n%2==0`.

### 4. Comparison and logic

```python
==  !=  <  >  <=  >=        # give a bool
5 == 5.0                    # True — same value, different types
1 < x < 10                  # chained comparison is allowed
and  or  not                # words, not symbols
```

- `=` assigns, `==` compares.

### 5. f-strings

```python
f"{temp:.1f}"           # 1 decimal            37.0
f"{name:<12}"           # left-align, width 12
f"{amount:>10}"         # right-align, width 10
f"{price:>10.2f}"       # right-align + 2 decimals
f"{1234567:,}"          # thousands separator  1,234,567
f"{unit!r}"             # exact value with quotes → shows hidden spaces / stray chars
f"{total=}"             # debug: prints  total=115.0
```

- Format spec after `:` → `[align][width][,][.precision][type]`.
- Use `!r` in error messages: `Unknown unit: 'F//'` shows the problem; `Unknown unit: F//` hides it.
- Debug prints (`{x=}`) are temporary — delete them before committing.

### 6. Functions

```python
def fahrenheit_to_celsius(fahrenheit: float) -> float:
    """Convert a temperature from Fahrenheit to Celsius."""
    return (fahrenheit - FAHRENHEIT_OFFSET) * CELSIUS_PER_FAHRENHEIT
```

- `name: type` = type hint for a parameter; `-> type` = what it returns. Python ignores hints at run time; **mypy checks them**.
- Docstring: first line inside the function, capital verb, full stop.
- A function call **becomes its return value**. If not stored in a name, the result is lost:
  `fahrenheit_to_celsius(t)` alone does nothing useful → `celsius = fahrenheit_to_celsius(t)`.
- One job per function: calculation functions have no `input()`/`print()`; `main()` talks to the user. That is what makes them testable.
- `-> None` for a function that returns nothing (often: it modifies its input).

### 7. File structure (every script)

```python
"""One line: what this file does."""

import math
from decimal import ROUND_HALF_UP, Decimal

CONSTANT_NAME = 100  # meaning of the value


def some_function(x: float) -> float:
    """What it does."""
    ...


def main() -> None:
    """Run the program."""
    ...


if __name__ == "__main__":
    main()
```

- Blank lines: 1 after docstring, 1 after imports, **2 before every top-level `def`** (`ruff format` does it).
- Comments: 2 spaces before `#`; explain the **meaning / why**, not what the code already says.
- No magic numbers: name constants by **meaning**. `PERCENT = 100` and `CENTS_PER_UNIT = 100` have the same value but different meanings → two constants.
- `if __name__ == "__main__":` → `main()` runs only when the file is executed, not when imported.
- `import math` → use as `math.isclose(...)`. `from decimal import Decimal` → use as `Decimal(...)`. Never `import *`.

### 8. Tests with `assert`

```python
assert math.isclose(fahrenheit_to_celsius(212), 100)   # float → math.isclose
assert to_cents(Decimal("115.00")) == 11500            # int / Decimal → ==
```

- Silence = passed. False → `AssertionError`, program stops.
- Expected values are computed **by hand**, from known facts (32 °F = 0 °C).
- Include a round trip (convert and back) and an edge case (e.g. a split with no remainder).
- Today a test caught a real bug: `celsius * ratio` instead of `celsius / ratio` gave 87.56 instead of 212.

### 9. Reading errors

Read a traceback **from the bottom up**: last line = error type + message; line above = the code; `line NN` = where.

| Error | Meaning | Example |
|---|---|---|
| `SyntaxError` | Python cannot read the code | `2name = "x"` |
| `TypeError` | wrong type for the operation | `"Age: " + 20` |
| `ValueError` | right type, invalid value | `int("3.9")`, `float("abc")` |
| `AssertionError` | an `assert` was False | a failing check |
| `IndentationError` | empty or badly indented block | `else:` with nothing under it |

mypy: `Incompatible return value type (got "Decimal", expected "int")` → you promised `int`, returned `Decimal`.

### 10. Decimal (money)

```python
from decimal import ROUND_HALF_UP, Decimal

CENT = Decimal("0.01")                                  # "2 digits after the point"
Decimal("33.33")                                        # with a point → from str
Decimal(100)                                            # whole number → int is fine (ruff FURB157)
Decimal(0.1)                                            # NEVER: the float is already wrong
price.quantize(CENT, rounding=ROUND_HALF_UP)            # round to the cent, school rounding
```

- `quantize` returns a **new** value → `price = price.quantize(...)` to keep it.
- `ROUND_HALF_UP`: nearest value; exactly half (5) goes up. `2.675 → 2.68`, `2.674 → 2.67`, `7 → 7.00`.
- `Decimal * int` works; `Decimal * float` is a `TypeError`.
- Splitting money: convert to **integer cents**, then `//` (share each) and `%` (cents left over) → shares add up exactly.

### 11. Names and objects

- A name is a **label** on an object, not a box. Assignment never copies: `b = a` puts a second label on the same object.
- `==` compares **values**; `is` compares **identity** (same object?). Use `is` only for `None`: `if x is None:`.
- `id(x)` = identity number. Same id → same object.

| Mutable (can change in place) | Immutable (never changes) |
|---|---|
| `list`, `dict`, `set` | `int`, `float`, `str`, `bool`, `Decimal`, `tuple` |

```python
a = [1, 2]; b = a; b.append(3)    # a is [1, 2, 3] — one object, two labels
x = 5; y = x; y += 1              # x is 5 — new object 6, label y moved
b = [9]                           # rebinding: b points to a NEW list, a unchanged
```

- Passing a list to a function does not copy it: the parameter is another label on the same list.
- Two styles: **mutate** (`-> None`, changes input) or **return new** (`-> list[...]`, input untouched). Make mutation obvious.