def validate_symbol(symbol):
    symbol = symbol.upper()
    if not symbol.endswith("USDT"):
        raise ValueError(f"Invalid symbol: {symbol}. Symbol must end with USDT")
    return symbol

def validate_side(side):
    side = side.upper()
    if side not in ["BUY" , "SELL"]:
        raise ValueError(f"Invalid side: {side}. Must be BUY or SELL")
    return side


def validate_order_type(order):
    order = order.upper()
    if order not in ["MARKET" , "LIMIT"]:
        raise ValueError(f"Invalid Order : {order}. Must be Market or limit")
    return order

def validate_quantity(quantity):
    try:
        quantity = float(quantity)
    except ValueError:
        raise ValueError("Quantity must be a number")
    
    if quantity <= 0:
        raise ValueError("Quantity must be greater than 0")
    
    return quantity

def validate_price(price, order_type):
    if order_type == "MARKET":
        return None
    
    if order_type == "LIMIT":
        if price is None:
            raise ValueError("Price is required for LIMIT orders")
        
        price = float(price)

        if price <= 0:
            raise ValueError("Price must be greater than 0")
        
        return price
        