from src.checksum import modulo11checksum


def test_good():
    assert modulo11checksum("0-306-40615-2")
    assert modulo11checksum("0-306-40615-X")


def test_bad():
    assert not modulo11checksum("2-266-11156-3")


def test_invalid_isbn10():
    assert not modulo11checksum("1234567890")


def test_edge_cases():
    assert not modulo11checksum("123")
    assert not modulo11checksum("12341222223344455")
    assert not modulo11checksum("X-305-21345-2")
    assert not modulo11checksum("3-305-21345-A")
