from src.bin_search import bin_search


def test_middle():
    assert bin_search([1, 2, 3, 4, 5], 3) == 2

def not_sorted_list():
    assert bin_search([2, 4, 1, 3], 1) == -1


def test_start():
    assert bin_search([1, 2, 3, 4], 2) == 1


def test_not_in_list():
    assert bin_search([1, 2, 3, 4], 5) == -1
