# python-core

Ten days of deliberate practice to write Python like a professional engineer:
language fundamentals, tested data structures written from scratch, and a real
async tool that collects job postings.

## Contents

| Folder | What it holds |
|---|---|
| `learn/` | One folder per module (`m01_basics` … `m13_internals`): small, tested programs |
| `ds/` | Data structures from scratch: stack, queue, linked list, hash map, LRU cache |
| `job_cli/` | Async CLI that fetches job postings from Greenhouse job boards |
| `dsa/` | Algorithm problems, one file each, with complexity analysis |
| `tests/` | pytest suite |
| `notes/` | Engineering log, Python notes, Big-O tables, performance measurements |

## Setup

Requires Python 3.14.

```bash
git clone git@github.com:Sif-Elharchaoui/python-core.git
cd python-core
python3 -m venv .venv
source .venv/bin/activate
pip install pytest ruff mypy httpx
```

## Run

Each script runs its own self-checks first, then the program:

```bash
python learn/m01_basics/temperature.py   # Celsius ↔ Fahrenheit converter
python learn/m01_basics/split_bill.py    # split a bill with tip, exact to the cent
python learn/m01_basics/names.py         # names vs objects, proven with asserts
python learn/m02_flow/fizzbuzz.py        # FizzBuzz with early returns
python learn/m02_flow/primes.py          # primes up to 50, O(√n) trial division
python learn/m02_flow/grades.py          # score → letter grade → grade points
```

## Quality checks

Every commit passes:

```bash
ruff format . && ruff check . && mypy .
```

## Progress

| Module | Topic | Status |
|---|---|---|
| m01 | Values, types, names vs objects | Done |
| m02 | Control flow | Done |
| m03 | Functions | Planned |
| m04–m05 | Data structures, text | Planned |
| m06–m07 | Errors, packages | Planned |
| m08–m09 | Files, OOP | Planned |
| m10 | Testing and quality | Planned |
| m11 | Iterators, generators, decorators | Planned |
| m12 | Concurrency | Planned |
| m13 | Internals and performance | Planned |