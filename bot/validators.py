def validate_side(side):
    if side not in ["BUY", "SELL"]:
        raise ValueError("Side must be BUY or SELL")


def validate_order_type(order_type):
    if order_type not in ["MARKET", "LIMIT", "STOP_LIMIT"]:
        raise ValueError("Order type must be MARKET, LIMIT or STOP_LIMIT")


def validate_quantity(qty):
    if qty <= 0:
        raise ValueError("Quantity must be greater than 0")