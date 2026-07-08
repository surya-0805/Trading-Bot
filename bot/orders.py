from binance.exceptions import BinanceAPIException
from bot.client import BinanceClient
from bot.logging_config import setup_logger

logger = setup_logger()


class OrderManager:
    def __init__(self):
        self.client = BinanceClient().get_client()

    def place_market_order(self, symbol, side, quantity):

        server_time = self.client.futures_time()["serverTime"]
        self.client.timestamp_offset = server_time - int(__import__("time").time() * 1000)

        try:
        
            logger.info(f"Placing MARKET {side} order for {symbol}")

            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="MARKET",
                quantity=quantity
            )

            logger.info(f"Order Success: {order}")

            return order

        except BinanceAPIException as e:
            logger.error(e)
            return None

        except Exception as e:
            logger.error(e)
            return None

    def place_limit_order(self, symbol, side, quantity, price):
        try:
            logger.info(f"Placing LIMIT {side} order for {symbol}")

            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="LIMIT",
                quantity=quantity,
                price=price,
                timeInForce="GTC"
            )

            logger.info(f"Order Success: {order}")

            return order

        except BinanceAPIException as e:
            logger.error(e)
            return None

        except Exception as e:
            logger.error(e)
            return None
        
        