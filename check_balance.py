import time
from bot.client import BinanceClient

client = BinanceClient().get_client()

# Synchronize local time with Binance server time
server_time = client.futures_time()["serverTime"]
client.timestamp_offset = server_time - int(time.time() * 1000)

account = client.futures_account()

print("Wallet Balance:", account["totalWalletBalance"])
print("Available Balance:", account["availableBalance"])