from bin_search import binSearch
import pytest
import random


def test_nothing():
        ls = []
        x = random.randint(-1000, 1000)
        assert binSearch(ls, x) == -1
        
        
def test_one():
        ls = [2]
        assert binSearch(ls, ls[0]) == 0
        
        
def test_next():
        ls = [1, 2, 3, 4, 5]
        assert binSearch(ls, ls[3]) == 3
        
        
def test_all():
        ls = [x for x in range(0, 100)]
        x = random.randint(0, 100)
        
        assert binSearch(ls, ls[x]) == x
        
def test_all2():
        ls = [x for x in range(0, 100)]
        x = random.randint(102, 1000)
        
        assert binSearch(ls, x) == -1

        
if __name__ == '__main__':
    pytest.main()
