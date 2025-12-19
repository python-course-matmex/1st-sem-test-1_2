import pytest

from src.bin_search import binsearch


@pytest.mark.parametrize(["arr","x","expected"],[
    ([1,2,3,4,5],2,1),
    ([6,7,8,9,10],8,2),
    ([11,12,13,14,15],14,3),
])
def test_standard_cases(arr,x,expected):
    assert binsearch(arr,x) == expected


@pytest.mark.parametrize(["arr","x","expected"],[
    ([10,20,30,40,50],10,0),
    ([50,60,80,90,100],100,4)
])
def test_border_cases(arr,x,expected):
    assert binsearch(arr,x) == expected

@pytest.mark.parametrize(["arr","x"],[
    ([1,2,3,4,5],12),
    ([6,7,8,9,12],43)
])
def test_not_exists(arr,x):
    assert binsearch(arr,x) == -1

def test_empty():
    assert binsearch([],123) == -1

