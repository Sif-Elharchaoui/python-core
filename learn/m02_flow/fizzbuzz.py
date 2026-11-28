"""Implement the FizzBuzz sequence for numbers from 1 to a defined limit.

Numbers divisible by 3 are replaced with "Fizz",
numbers divisible by 5 with "Buzz", and numbers divisible
by both with "FizzBuzz".
"""

FIZZ_DIVISOR = 3
BUZZ_DIVISOR = 5
LIMIT = 100


def fizzbuzz_word(number: int) -> str:
    """Return the appropriate FizzBuzz word for a number."""
    if number % FIZZ_DIVISOR == 0 and number % BUZZ_DIVISOR == 0:
        return "FizzBuzz"
    elif number % FIZZ_DIVISOR == 0:
        return "Fizz"
    elif number % BUZZ_DIVISOR == 0:
        return "Buzz"
    else:
        return str(number)


def run_checks() -> None:
    """Verify the expected FizzBuzz behavior."""

    assert fizzbuzz_word(1) == "1"
    assert fizzbuzz_word(3) == "Fizz"
    assert fizzbuzz_word(5) == "Buzz"
    assert fizzbuzz_word(15) == "FizzBuzz"
    assert fizzbuzz_word(30) == "FizzBuzz"
    assert fizzbuzz_word(98) == "98"


def main() -> None:
    """Run checks and print the FizzBuzz sequence."""
    run_checks()
    for number in range(1, LIMIT + 1):
        result = fizzbuzz_word(number)
        print(result)


if __name__ == "__main__":
    main()
