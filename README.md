# python-foundations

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
git clone git@github.com:<your-username>/python-foundations.git
cd python-foundations
python3 -m venv .venv
source .venv/bin/activate
pip install pytest ruff mypy httpx
```

## Run

```bash
python learn/m01_basics/temperature.py
```

## Quality checks

Every commit passes:

```bash
ruff format . && ruff check . && mypy .
```

## Progress

| Module | Topic | Status |
|---|---|---|
| m01 | Values, types, names vs objects | In progress |
| m02 | Control flow | Planned |
| m03 | Functions | Planned |
| m04–m05 | Data structures, text | Planned |
| m06–m07 | Errors, packages | Planned |
| m08–m09 | Files, OOP | Planned |
| m10 | Testing and quality | Planned |
| m11 | Iterators, generators, decorators | Planned |
| m12 | Concurrency | Planned |
| m13 | Internals and performance | Planned |