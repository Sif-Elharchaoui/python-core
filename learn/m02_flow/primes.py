"""Find and print prime numbers up to a specified limit."""

SMALLEST_PRIME = 2
LIMIT = 50


def is_prime(number: int) -> bool:
    """Return True if number is prime, using trial division up to its square root."""
    if number < SMALLEST_PRIME:
        return False

    divisor = SMALLEST_PRIME
    while divisor * divisor <= number:
        if number % divisor == 0:
            return False
        divisor += 1

    return True


def primes_up_to(limit: int) -> list[int]:
    """Return all primes from 2 up to and including limit."""
    primes = []
    for number in range(SMALLEST_PRIME, limit + 1):
        if is_prime(number):
            primes.append(number)
    return primes


def run_checks() -> None:
    """Verify primality on edge cases and known primes."""
    assert is_prime(0) is False
    assert is_prime(1) is False
    assert is_prime(2) is True
    assert is_prime(9) is False
    assert is_prime(29) is True
    assert is_prime(97) is True
    assert primes_up_to(20) == [2, 3, 5, 7, 11, 13, 17, 19]


def main() -> None:
    """Run the self-checks, then print every prime up to LIMIT."""
    run_checks()
    print(primes_up_to(LIMIT))


if __name__ == "__main__":
    main()
