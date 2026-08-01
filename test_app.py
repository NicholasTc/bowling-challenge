# Tests for the bowling score calculator.
# Run with:  python3 test_app.py

from app import calculate_score


def make_rolls(value, count):
    rolls = []
    for i in range(count):
        rolls.append(value)
    return rolls


def test_gutter_game():
    # 20 rolls of 0 -> 0
    rolls = make_rolls(0, 20)
    assert calculate_score(rolls) == 0


def test_all_ones():
    # 20 rolls of 1 -> 20
    rolls = make_rolls(1, 20)
    assert calculate_score(rolls) == 20


def test_all_nine_zero():
    # 10 frames of (9, 0) -> 90
    rolls = []
    for i in range(10):
        rolls.append(9)
        rolls.append(0)
    assert calculate_score(rolls) == 90


def test_one_spare():
    # 5, 5, 3, then all zeros -> 16
    rolls = [5, 5, 3] + make_rolls(0, 17)
    assert calculate_score(rolls) == 16


def test_one_strike():
    # 10, 3, 4, then all zeros -> 24
    rolls = [10, 3, 4] + make_rolls(0, 16)
    assert calculate_score(rolls) == 24


def test_perfect_game():
    # 12 strikes in a row -> 300
    rolls = make_rolls(10, 12)
    assert calculate_score(rolls) == 300


def test_spare_in_tenth_frame():
    # 18 zeros, then spare 5 5, then bonus roll 7 -> 17
    rolls = make_rolls(0, 18) + [5, 5, 7]
    assert calculate_score(rolls) == 17


if __name__ == "__main__":
    test_gutter_game()
    test_all_ones()
    test_all_nine_zero()
    test_one_spare()
    test_one_strike()
    test_perfect_game()
    test_spare_in_tenth_frame()
    print("all tests passed")
