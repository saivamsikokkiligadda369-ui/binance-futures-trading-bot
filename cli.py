import typer
from rich.console import Console
from rich.table import Table
from bot.logging_config import setup
from bot.client import FuturesClient
from bot.orders import build

app=typer.Typer()
console=Console()

@app.command()
def order(symbol:str, side:str, type:str, quantity:float, price:float=None, stop_price:float=None):
    setup()
    client=FuturesClient()
    params=build(symbol,side,type,quantity,price,stop_price)

    table=Table(title="Order Request")
    table.add_column("Field"); table.add_column("Value")
    for k,v in params.items():
        table.add_row(str(k), str(v))
    console.print(table)

    res=client.create(**params)

    out=Table(title="Order Response")
    out.add_column("Field"); out.add_column("Value")
    for key in ["orderId","status","executedQty","avgPrice","symbol","side","type"]:
        out.add_row(key, str(res.get(key)))
    console.print(out)
    console.print("[bold green]SUCCESS: Order placed[/bold green]")

if __name__=="__main__":
    app()
