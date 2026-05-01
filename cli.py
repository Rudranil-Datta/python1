import argparse
from bot.orders import (
    place_market_order,
    place_limit_order,
    place_stop_limit_order
)
from bot.validators import validate_side, validate_order_type, validate_quantity
from bot.logging_config import setup_logging

setup_logging()


def print_order_summary(args):
    print("\n========== ORDER REQUEST ==========")
    print(f"Symbol     : {args.symbol}")
    print(f"Side       : {args.side}")
    print(f"Type       : {args.type}")
    print(f"Quantity   : {args.quantity}")

    if args.type == "LIMIT":
        print(f"Price      : {args.price}")

    if args.type == "STOP_LIMIT":
        print(f"Price      : {args.price}")
        print(f"Stop Price : {args.stop_price}")

    print("==================================\n")


def print_order_response(response):
    print("\n========== ORDER RESPONSE ==========")

    order_id = response.get("orderId", "N/A")
    status = response.get("status", "N/A")
    executed_qty = response.get("executedQty", "N/A")
    avg_price = response.get("avgPrice") or "N/A"

    print(f"Order ID       : {order_id}")
    print(f"Status         : {status}")
    print(f"Executed Qty   : {executed_qty}")
    print(f"Average Price  : {avg_price}")

    print("===================================\n")


def main():
    parser = argparse.ArgumentParser(
        description="Binance Futures Testnet Trading Bot CLI"
    )

    parser.add_argument("--symbol", required=True)
    parser.add_argument("--side", required=True)
    parser.add_argument("--type", required=True)
    parser.add_argument("--quantity", required=True, type=float)
    parser.add_argument("--price", type=float)
    parser.add_argument("--stop_price", type=float)

    args = parser.parse_args()

    try:
        # Validation
        validate_side(args.side)
        validate_order_type(args.type)
        validate_quantity(args.quantity)

        print_order_summary(args)

        # Execution
        if args.type == "MARKET":
            response = place_market_order(
                args.symbol, args.side, args.quantity
            )

        elif args.type == "LIMIT":
            if args.price is None:
                raise ValueError("Price is required for LIMIT order")

            response = place_limit_order(
                args.symbol, args.side, args.quantity, args.price
            )

        elif args.type == "STOP_LIMIT":
            if args.price is None or args.stop_price is None:
                raise ValueError("Both price and stop_price are required for STOP_LIMIT")

            response = place_stop_limit_order(
                args.symbol,
                args.side,
                args.quantity,
                args.price,
                args.stop_price
            )

        # Output
        if response:
            print_order_response(response)
            print("✅ Order executed successfully")
        else:
            print("❌ Order failed")

    except ValueError as ve:
        print(f"\n❌ Input Error: {ve}")

    except Exception as e:
        print(f"\n❌ System Error: {e}")


if __name__ == "__main__":
    main()