def side(v):
    v=v.upper()
    if v not in ('BUY','SELL'): raise ValueError('side must be BUY or SELL')
    return v

def order_type(v):
    v=v.upper()
    if v not in ('MARKET','LIMIT','STOP_MARKET'): raise ValueError('invalid type')
    return v

def positive(x,name='value'):
    x=float(x)
    if x<=0: raise ValueError(f'{name} must be > 0')
    return x

def symbol(v):
    v=v.upper()
    if not v.endswith('USDT'): raise ValueError('symbol must end with USDT')
    return v
