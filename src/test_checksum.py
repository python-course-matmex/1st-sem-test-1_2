from checksum import modulo11Checksum
import pytest

def test1():
        num = "99921-58-10-7"
        assert modulo11Checksum(num) == True
        
        
def test1_wrong():
        num = "99921-58-10-4"
        assert modulo11Checksum(num) == False
        
def test_wiki():
        num = "2-266-11156-6"
        assert modulo11Checksum(num) == True
        
        
def test_wiki_wrong():
        num = "2-266-11156-3"
        assert modulo11Checksum(num) == False
        
if __name__ == '__main__':
    pytest.main()
