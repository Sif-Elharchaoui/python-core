# Engineering log

Three lines per day: what I learned, what confused me, one trade-off or Big-O.

---

## 2026-11-27 (Fri), Day 1: m01 basics

- **Learned:** names are labels on objects, so `b = a` shares one list; tests (`assert`) and mypy caught two real bugs in my code (`*` instead of `/`, `Decimal` returned where `int` was promised).
- **Confused:** `.quantize(CENT, rounding=ROUND_HALF_UP)` and why money is split in integer cents; clear now, but I need practice writing it from memory.
- **Trade-off:** `float` is fast and fine for temperatures but inexact; `Decimal` is exact and required for money, at the cost of more verbose code. Same idea: mutate a list (`-> None`, no copy) vs return a new one (safer, costs a copy).