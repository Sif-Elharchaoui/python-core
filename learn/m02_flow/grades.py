"""Convert numeric scores into letter grades and grade points."""

A_MIN = 90
B_MIN = 80
C_MIN = 70
D_MIN = 60
MIN_SCORE = 0
MAX_SCORE = 100


def letter_grade(score: int) -> str:
    """Return the letter grade corresponding to a score."""
    if not MIN_SCORE <= score <= MAX_SCORE:
        raise ValueError(f"Score must be between {MIN_SCORE} and {MAX_SCORE}, got {score}")

    if score >= A_MIN:
        return "A"
    if score >= B_MIN:
        return "B"
    if score >= C_MIN:
        return "C"
    if score >= D_MIN:
        return "D"

    return "F"


def grade_points(letter: str) -> float:
    """Return the grade points corresponding to a letter grade."""
    match letter:
        case "A":
            return 4.0
        case "B":
            return 3.0
        case "C":
            return 2.0
        case "D":
            return 1.0
        case "F":
            return 0.0
        case _:
            raise ValueError(f"Unknown letter grade: {letter!r}")


def run_checks() -> None:
    """Verify grade boundaries and grade point conversions."""
    assert letter_grade(100) == "A"
    assert letter_grade(90) == "A"
    assert letter_grade(89) == "B"
    assert letter_grade(80) == "B"
    assert letter_grade(79) == "C"
    assert letter_grade(60) == "D"
    assert letter_grade(59) == "F"
    assert letter_grade(0) == "F"

    assert grade_points("A") == 4.0
    assert grade_points("F") == 0.0


def main() -> None:
    """Run checks, read a score, and display its grade and points."""
    run_checks()

    score = int(input("Score: "))
    letter = letter_grade(score)
    points = grade_points(letter)

    print(f"Score {score} → {letter} ({points} points)")


if __name__ == "__main__":
    main()
