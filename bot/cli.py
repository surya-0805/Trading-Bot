import argparse
from bot.orders import OrderManager
from bot.validators import (
    validate_symbol,
    validate_side,
    validate_order_type,
    validate_quantity,
    validate_price,
)


def run():
    parser = argparse.ArgumentParser(description="Binance Futures Trading Bot")

    parser.add_argument("--symbol", required=True)
    parser.add_argument("--side", required=True)
    parser.add_argument("--type", required=True)
    parser.add_argument("--quantity", required=True, type=float)
    parser.add_argument("--price", type=float)

    args = parser.parse_args()

    symbol = validate_symbol(args.symbol)
    side = validate_side(args.side)
    order_type = validate_order_type(args.type)
    quantity = validate_quantity(args.quantity)
    price = validate_price(args.price)

    manager = OrderManager()

    if order_type == "MARKET":
        response = manager.place_market_order(
            symbol,
            side,
            quantity,
        )
    else:
        if price is None:
            print("LIMIT order requires --price")
            return

        response = manager.place_limit_order(
            symbol,
            side,
            quantity,
            price,
        )

    print("\n===== Order Result =====")
    print(response)