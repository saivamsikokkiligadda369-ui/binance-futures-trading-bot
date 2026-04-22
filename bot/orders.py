from bot.validators import side, order_type, positive, symbol

def build(symbol_v, side_v, type_v, quantity, price=None, stop_price=None):
    t=order_type(type_v)
    params={
        "symbol":symbol(symbol_v),
        "side":side(side_v),
        "type":t,
        "quantity":positive(quantity,'quantity')
    }
    if t=="LIMIT":
        params["price"]=positive(price,'price')
        params["timeInForce"]="GTC"
    if t=="STOP_MARKET":
        params["stopPrice"]=positive(stop_price,'stop_price')
    return params
