
"""Split a bill with tip so that the shares add up exactly to the total."""

from decimal import ROUND_HALF_UP, Decimal

CENT = Decimal("0.01")  # Smallest unit of money
CENTS_PER_UNIT = 100  # Centimes in one dirham
PERCENT = 100  # A percentage is a value out of 100

LABEL_WIDTH = 12  # Characters reserved for the row label
AMOUNT_WIDTH = 10  # Characters reserved for the amount


def calculate_tip(bill: Decimal, tip_percent: Decimal) -> Decimal:
    """Return the tip for the bill, rounded to the cent."""
    tip = bill * tip_percent / PERCENT
    return tip.quantize(CENT, rounding=ROUND_HALF_UP)


def to_cents(amount: Decimal) -> int:
    """Convert an amount of money to a whole number of centimes."""
    return int(amount * CENTS_PER_UNIT)


def base_share_cents(total_cents: int, people: int) -> int:
    """Return the centimes every person pays at minimum."""
    return total_cents // people


def extra_cent_count(total_cents: int, people: int) -> int:
    """Return how many people pay one extra centime."""
    return total_cents % people


def format_row(label: str, amount: Decimal) -> str:
    """Return one aligned receipt row with two decimal places."""
    return f"{label:<{LABEL_WIDTH}}{amount:>{AMOUNT_WIDTH}.2f}"


def run_checks() -> None:
    """Verify the bill calculations and receipt formatting."""
    assert calculate_tip(Decimal("100"), Decimal("15")) == Decimal("15.00")
    assert calculate_tip(Decimal("33.33"), Decimal("10")) == Decimal("3.33")
    assert to_cents(Decimal("115.00")) == 11500
    assert base_share_cents(11500, 3) == 3833
    assert extra_cent_count(11500, 3) == 1
    assert extra_cent_count(10000, 4) == 0
    assert format_row("Total:", Decimal("115")) == "Total:          115.00"

    print("All checks passed!")


def main() -> None:
    """Run the self-checks, then split a bill entered by the user."""
    run_checks()

    bill = Decimal(input("Bill amount: "))
    tip_percent = Decimal(input("Tip percent: "))
    people = int(input("People: "))

    if people <= 0:
        raise ValueError("The number of people must be greater than zero.")

    tip = calculate_tip(bill, tip_percent)
    total = bill + tip
    total_cents = to_cents(total)
    base_cents = base_share_cents(total_cents, people)
    extra = extra_cent_count(total_cents, people)

    share = Decimal(base_cents) / CENTS_PER_UNIT

    print()
    print(format_row("Bill:", bill))
    print(format_row(f"Tip ({tip_percent}%):", tip))
    print(format_row("Total:", total))
    print(format_row("Each pays:", share))

    if extra > 0:
        print(f"{extra} person(s) pay {CENT:.2f} extra to cover rounding.")


if __name__ == "__main__":
    main()
