import logging
from binance.exceptions import BinanceAPIException
from .validators import validate_order

def place_order(client, symbol, side, order_type, quantity, price=None):
    try:
        validate_order(symbol, side, order_type, quantity, price)

        order_data = {
            "symbol": symbol,
            "side": side,
            "type": order_type,
            "quantity": quantity
        }

        if order_type == "LIMIT":
            order_data["price"] = price
            order_data["timeInForce"] = "GTC"

        logging.info(f"Order Request: {order_data}")

        response = client.futures_create_order(**order_data)

        logging.info(f"Order Response: {response}")

        return response

    except BinanceAPIException as e:
        logging.error(f"API Error: {e}")
        return {"error": str(e)}

    except Exception as e:
        logging.error(f"General Error: {e}")
        return {"error": str(e)}