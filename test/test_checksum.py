from src.checksum import modulo11checksum


def test_good():
    assert modulo11checksum("2-266-11156-6")


def test_bad():
    assert not modulo11checksum("2-266-11156-3")

def test_x():
    assert modulo11checksum("0-8044-2957-X")

def test_no_correct():
    assert not modulo11checksum("123456789Y")

def test_len():
    assert not modulo11checksum("31231")


