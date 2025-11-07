from src.check_sum import modulo_11_check_sum


def test_good():
    assert modulo_11_check_sum("2-266-11156-8")


def test_bad():
    assert not modulo_11_check_sum("2-266-11156-3")


# НОВЫЕ ТЕСТЫ ДЛЯ ИСПРАВЛЕННЫХ БАГОВ:

# Тест с пустым списком
def test_empty_string():
    assert not modulo_11_check_sum("")

# Тест с коротким ISBN
def test_short_isbn():
    assert not modulo_11_check_sum("111")

# Тест с неправильными символами
def test_invalid_characters():
    assert not modulo_11_check_sum("abcd!@#!")
