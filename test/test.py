from src.back import utils 

def test_dummy_function():
    expect = 5
    result = utils.dummy_model(5)    
    assert result == expect 

    