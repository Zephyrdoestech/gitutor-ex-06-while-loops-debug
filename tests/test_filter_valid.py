from src.filter_valid import filter_valid


def test_terminates_with_negative_values():
    assert filter_valid([-5, 10, -1, 0, 25]) == [10, 0, 25]


def test_keeps_non_negative_values():
    assert filter_valid([0, 3, 7]) == [0, 3, 7]
