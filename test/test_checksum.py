from src.checksum import modulo_11_checksum


def test_good():
    assert modulo_11_checksum("0-306-40615-2")


def test_whith_x():
    assert modulo_11_checksum("0-8044-2957-X")


def test_bad():
    assert not modulo_11_checksum("2-266-11156-3")
