from src.bin_search import bin_search


def test_middle():
    assert bin_search([1, 2, 3, 4, 5], 4) == 3


def test_start():
    assert bin_search([1, 2, 3, 4], 2) == 1


def test_not_in_list():
    assert bin_search([1, 2, 3, 4], 5) == -1



# НОВЫЕ ТЕСТЫ ДЛЯ ИСПРАВЛЕННЫХ БАГОВ:

#Тест для проверки пустого списка
def test_empty_list():
    assert bin_search([], 5) == -1


#Тесты для проверки после исправления while
def test_single_element():
    assert bin_search([3], 3) == 0


def test_last_element():
    assert bin_search([1, 2, 3], 3) == 2
