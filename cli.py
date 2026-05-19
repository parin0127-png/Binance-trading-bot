import click
from bot.client import get_client
from bot.orders import place_market_order, place_limit_order
from bot.validators import validate_symbol, validate_side, validate_order_type, validate_quantity, validate_price
from bot.logging_config import setup_logger


def print_order(response):
    print(f"""
╔══════════════════════════════════════════════════╗
║🧾 ORDER CONFORMATION ✔️                           ║   
╠══════════════════════════════════════════════════╣
║> Order ID      : {response.get('orderId' , 'N/A'):<32}║
║> Status        : {response.get('status' , 'N/A'):<32}║
║> Executed Qty  : {response.get('executedQty' , 'N/A'):<32}║
║> Avg Price     : {response.get('avgPrice', 'N/A'):<32}║
╚══════════════════════════════════════════════════╝
          """)

@click.command()
@click.option("--symbol" , required = True, help = "Trading pair e.g. BTCUSDT")
@click.option("--side" , required = True, help = "BUY or SELL")
@click.option("--order-type" , required = True , help = "MARKET or LIMIT")
@click.option("--quantity" , required = True, help = "Order quantity")
@click.option("--price" , default = None , help = "Price for LIMIT orders")


def main(symbol, side , order_type, quantity, price):
    logger = setup_logger("cli")

    try:
        symbol = validate_symbol(symbol)
        side = validate_side(side)
        order_type = validate_order_type(order_type)
        quantity = validate_quantity(quantity)
        price = validate_price(price, order_type)
    except ValueError as e:
        logger.error(f"Validation error: {e}")
        print(f"Error: {e}")
        return
    
    summary = f"{order_type} {side} {quantity} {symbol} at {price}"
    print(f"""
+————————————————————————————————————————————————————————————————————+
|Order Summary : {summary:<33}                  |         
+————————————————————————————————————————————————————————————————————+""")
    
    client = get_client()

    try:
        if order_type == "MARKET":
            response = place_market_order(client, symbol, side, quantity)
        
        if order_type == "LIMIT":
           response = place_limit_order(client, symbol, side, quantity, price)
    except ValueError as e:
        logger.error(f"Order failed: {e}")
        print(f"Error placing order: {e}")
        return
    print_order(response)
    

    
if __name__ == "__main__":
    main()