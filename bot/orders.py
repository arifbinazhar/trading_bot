
import os
from binance.exceptions import BinanceRequestException
from bot.logging_config import setup_logging
from bot.client import BinanceClientWrapper
from bot.validators import validate_symbol, validate_side, validate_quantity, validate_order_type, validate_price

def place_market_order(client_wrapper: BinanceClientWrapper, symbol: str, side: str, quantity: float):
    """Places a market order on the Binance Futures Testnet."""
    logger = setup_logging()
    order_type = 'MARKET'
    logger.info(f"Attempting to place a {side} {order_type} order for {quantity} {symbol}.")

    try:
        validate_symbol(symbol)
        validate_side(side)
        validate_quantity(quantity)
        validate_order_type(order_type)

        params = {
            'symbol': symbol.upper(),
            'side': side.upper(),
            'type': order_type,
            'quantity': quantity
        }

        logger.info(f"Sending market order request with parameters: {params}")
        response = client_wrapper.client.futures_create_order(**params)
        logger.info(f"Market order placed successfully for {symbol}: {response}")
        return response
    except ValueError as ve:
        logger.error(f"Input validation error for market order: {ve}")
        return None
    except BinanceRequestException as bre:
        logger.error(f"Binance API Error placing market order for {symbol} (Code: {bre.code}, Message: {bre.message}): {bre}", exc_info=True)
        return None
    except Exception as e:
        logger.error(f"An unexpected error occurred while placing market order for {symbol}: {e}", exc_info=True)
        return None

def place_limit_order(client_wrapper: BinanceClientWrapper, symbol: str, side: str, quantity: float, price: float):
    """Places a limit order on the Binance Futures Testnet."""
    logger = setup_logging()
    order_type = 'LIMIT'
    logger.info(f"Attempting to place a {side} {order_type} order for {quantity} {symbol} at price {price}.")

    try:
        validate_symbol(symbol)
        validate_side(side)
        validate_quantity(quantity)
        validate_order_type(order_type)
        validate_price(price, order_type)

        params = {
            'symbol': symbol.upper(),
            'side': side.upper(),
            'type': order_type,
            'timeInForce': 'GTC',
            'quantity': quantity,
            'price': price
        }

        logger.info(f"Sending limit order request with parameters: {params}")
        response = client_wrapper.client.futures_create_order(**params)
        logger.info(f"Limit order placed successfully for {symbol}: {response}")
        return response
    except ValueError as ve:
        logger.error(f"Input validation error for limit order: {ve}")
        return None
    except BinanceRequestException as bre:
        logger.error(f"Binance API Error placing limit order for {symbol} (Code: {bre.code}, Message: {bre.message}): {bre}", exc_info=True)
        return None
    except Exception as e:
        logger.error(f"An unexpected error occurred while placing limit order for {symbol}: {e}", exc_info=True)
        return None
