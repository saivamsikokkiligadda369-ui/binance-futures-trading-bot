from bot.validators import side, positive
def test_side():
    assert side("buy")=="BUY"
def test_positive():
    assert positive(1)==1
