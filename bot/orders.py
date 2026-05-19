from bot.logging_config import setup_logger


def place_market_order(client , symbol, side, quantity):
    logger = setup_logger("orders")

    try : 
        logger.info(f"Placing MARKET {side} order for {quantity} {symbol}")
        response = client.futures_create_order(symbol = symbol, side = side, type = "MARKET" , quantity = quantity)
        logger.info(f"Order placed | ID : {response.get('orderId')} | Status : {response.get('status')}")
        return response
    except Exception as e:
        logger.error(f"Error placing order: {e}")
        raise

def place_limit_order(client , symbol, side, quantity, price):
    logger = setup_logger("orders")

    try:
        logger.info(f"Placing LIMIT {side} order for {quantity} {symbol}")
        response = client.futures_create_order(symbol = symbol, side = side, type = "LIMIT" , price = price, timeInForce = "GTC", quantity = quantity)
        logger.info(f"Order placed | ID : {response.get('orderId')} | Status : {response.get('status')}")
        return response
    except Exception as e:
        logger.error(f"Error placing order: {e}")
        raise