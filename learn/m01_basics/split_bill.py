"""Split a bill with tip so that the shares add up exactly to the total."""

from decimal import ROUND_HALF_UP, Decimal

CENT = Decimal("0.01")  # smallest unit of money; used to round to 2 decimals
CENTS_PER_UNIT = 100  # centimes in one dirham
PERCENT = 100  # a percentage is a value out of 100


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
    """Return how many people pay one extra centime so the total is exact."""
    return total_cents % people


def run_checks() -> None:
    """Verify the bill calculations against known values."""
    assert calculate_tip(Decimal(100), Decimal(15)) == Decimal("15.00")
    assert calculate_tip(Decimal("33.33"), Decimal(10)) == Decimal("3.33")
    assert to_cents(Decimal("115.00")) == 11500
    assert base_share_cents(11500, 3) == 3833
    assert extra_cent_count(11500, 3) == 1
    assert extra_cent_count(10000, 4) == 0

    print("All checks passed!")


def main() -> None:
    """Run the self-checks."""
    run_checks()
    print("All checks passed.")


if __name__ == "__main__":
    main()
