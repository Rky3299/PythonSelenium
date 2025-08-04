import pytest



@pytest.mark.regression

def test_regression():
    print("Test 1")



# def test_regression2():
#     print("Test 1")




@pytest.mark.xfail
def test_regression2():
    print("Test 1")
    assert 4 == 5


# @pytest.mark.regression
# def test_regression2():
#     print("Test 1")



@pytest.mark.sanity
def test_regression2():
    print("Test 1")