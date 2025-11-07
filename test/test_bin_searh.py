from src.bin_search import bin_search


def test_middle():
    assert bin_search([1, 2, 3, 4, 5], 4) == 3


def test_start():
    assert bin_search([1, 2, 3, 4], 2) == 1


def test_one_value():
    assert bin_search([6], 6) == 0


def test_not_in_list():
    assert bin_search([1, 2, 3, 4], 5) == -1
