"""Convert temperatures between Celsius and Fahrenheit."""

import math

FAHRENHEIT_OFFSET = 32
CELSIUS_PER_FAHRENHEIT = 5 / 9


def fahrenheit_to_celsius(fahrenheit: float) -> float:
    """Convert a temperature from Fahrenheit to Celsius."""
    return (fahrenheit - FAHRENHEIT_OFFSET) * CELSIUS_PER_FAHRENHEIT


def celsius_to_fahrenheit(celsius: float) -> float:
    """Convert a temperature from Celsius to Fahrenheit ."""
    return celsius / CELSIUS_PER_FAHRENHEIT + FAHRENHEIT_OFFSET


def run_checks() -> None:
    """Verify both conversions against known temperatures."""
    assert math.isclose(fahrenheit_to_celsius(32), 0)  # freezing point
    assert math.isclose(fahrenheit_to_celsius(212), 100)  # boiling point
    assert math.isclose(fahrenheit_to_celsius(-40), -40)  # -40 is the same in both scales
    assert math.isclose(celsius_to_fahrenheit(100), 212)  # boiling point, other direction
    assert math.isclose(fahrenheit_to_celsius(celsius_to_fahrenheit(25)), 25)  # round trip


def main() -> None:
    """Run the self-checks, then convert a temperature entered by the user."""
    run_checks()
    unit = input("Unit (C or F): ").strip().upper()
    temperature = float(input("Temperature: "))  # ValueError if the input is not a number
    if unit == "F":
        celsius = fahrenheit_to_celsius(temperature)
        print(f"{temperature:.1f} °F = {celsius:.1f} °C")
    elif unit == "C":
        fahrenheit = celsius_to_fahrenheit(temperature)
        print(f"{temperature:.1f} °C = {fahrenheit:.1f} °F")

    else:
        print(f"Unknown unit: {unit!r}")


if __name__ == "__main__":
    main()
