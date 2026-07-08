import os
from pathlib import Path

from dotenv import load_dotenv
from binance.client import Client

# Load .env from the project root
BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")


class BinanceClient:
    def __init__(self):
        api_key = os.getenv("API_KEY")
        api_secret = os.getenv("API_SECRET")

        if not api_key or not api_secret:
            raise ValueError("API_KEY or API_SECRET not found in .env file.")

        self.client = Client(
    api_key=api_key,
    api_secret=api_secret,
    testnet=True
)

            # Automatically synchronize time with Binance
        self.client.FUTURES_URL = "https://testnet.binancefuture.com/fapi"
        

    def get_client(self):
        return self.client