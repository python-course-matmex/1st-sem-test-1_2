import pytest

from src.checksum import modulo11checksum


@pytest.mark.parametrize(
    "isbnnum", ["2266111566", "0-393-04002-X", "   sadasdsadsada0-13-110362-8"]
)
def test_standard_cases_true(isbnnum):
    assert modulo11checksum(isbnnum) is True


@pytest.mark.parametrize(
    "isbnnum", ["2266111563", "1-57231-999-1", "   asasasa-97859504129-6-9"]
)
def test_standard_cases_false(isbnnum):
    assert modulo11checksum(isbnnum) is False


@pytest.mark.parametrize("isbnnum", ["5038502", "0-0615-3", "   asasasa-29-6-9"])
def test_inccorect_input(isbnnum):
    assert modulo11checksum(isbnnum) is False
