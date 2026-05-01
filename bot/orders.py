from bot.client import get_client
import logging
import json


def place_market_order(symbol, side, quantity):
    try:
        client = get_client()

        logging.info(f"Placing MARKET order | {symbol} | {side} | qty={quantity}")

        order = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="MARKET",
            quantity=quantity,
            positionSide="BOTH",
            newOrderRespType="RESULT"
        )

        logging.info("MARKET order response:\n" + json.dumps(order, indent=2))
        return order

    except Exception as e:
        logging.error(f"MARKET order failed: {e}")
        raise e


def place_limit_order(symbol, side, quantity, price):
    try:
        client = get_client()

        logging.info(f"Placing LIMIT order | {symbol} | {side} | qty={quantity} | price={price}")

        order = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="LIMIT",
            quantity=quantity,
            price=price,
            timeInForce="GTC",
            positionSide="BOTH",
            newOrderRespType="RESULT"
        )

        logging.info("LIMIT order response:\n" + json.dumps(order, indent=2))
        return order

    except Exception as e:
        logging.error(f"LIMIT order failed: {e}")
        raise e


def place_stop_limit_order(symbol, side, quantity, price, stop_price):
    try:
        client = get_client()

        logging.info(
            f"Placing STOP-LIMIT order | {symbol} | {side} | qty={quantity} | price={price} | stop={stop_price}"
        )

        order = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="STOP",
            quantity=quantity,
            price=price,
            stopPrice=stop_price,
            timeInForce="GTC",
            positionSide="BOTH",
            newOrderRespType="RESULT"
        )

        logging.info("STOP-LIMIT order response:\n" + json.dumps(order, indent=2))
        return order

    except Exception as e:
        logging.error(f"STOP-LIMIT order failed: {e}")
        raise e