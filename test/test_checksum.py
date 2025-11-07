from src.checksum import modulo11Checksum


def test_good():
    assert modulo11Checksum("2-266-11156-8")
    
def test_good2():
    assert modulo11Checksum("2-22X-11156-8")

def test_bad():
    assert not modulo11Checksum("2-266-11156-3")
    
def test_bad2():
    assert not modulo11Checksum("2-266-1156-3")
