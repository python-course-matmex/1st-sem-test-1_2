from src.checksum import modulo11Checksum


def test_good():
    assert modulo11Checksum("2-266-11156-6")


def test_bad():
    assert not modulo11Checksum("2-266-11156-3")
    
def test_with_x():
    assert modulo11Checksum("156-881-111-x")
    
