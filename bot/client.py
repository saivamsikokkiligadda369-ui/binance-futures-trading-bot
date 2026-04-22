import os, logging
from dotenv import load_dotenv
from binance.client import Client
from binance.exceptions import BinanceAPIException
from tenacity import retry, stop_after_attempt, wait_fixed
log=logging.getLogger(__name__)

class FuturesClient:
    def __init__(self):
        load_dotenv()
        k=os.getenv("BINANCE_API_KEY")
        s=os.getenv("BINANCE_API_SECRET")
        if not k or not s:
            raise ValueError("Missing API keys in .env")
        self.client=Client(k,s)
        self.client.FUTURES_URL="https://testnet.binancefuture.com/fapi"

    @retry(stop=stop_after_attempt(3), wait=wait_fixed(2))
    def create(self, **params):
        try:
            log.info("REQUEST %s", params)
            r=self.client.futures_create_order(**params)
            log.info("RESPONSE %s", r)
            return r
        except BinanceAPIException as e:
            log.exception("Binance API Error")
            raise RuntimeError(f"Binance API Error: {e.message}")
