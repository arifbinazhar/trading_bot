
import argparse
import os
import sys
from binance.exceptions import BinanceRequestException

# Add the current directory to sys.path to allow importing local modules
# This ensures the bot package is discoverable when cli.py is run directly.
if os.getcwd() not in sys.path:
    sys.path.insert(0, os.getcwd())

from bot.logging_config import setup_logging
from bot.client import BinanceClientWrapper
from bot.orders import place_market_order, place_limit_order

def main():
    logger = setup_logging()
    parser = argparse.ArgumentParser(description='Binance Futures Trading Bot CLI.')

    parser.add_argument('--api_key', type=str, required=True, help='Your Binance API Key.')
    parser.add_argument('--api_secret', type=str, required=True, help='Your Binance API Secret.')
    parser.add_argument('--symbol', type=str, required=True, help='Trading pair (e.g., BTCUSDT).')
    parser.add_argument('--side', type=str, required=True, choices=['BUY', 'SELL'], help='Order side (BUY or SELL).')
    parser.add_argument('--order_type', type=str, required=True, choices=['MARKET', 'LIMIT'], help='Order type (MARKET or LIMIT).')
    parser.add_argument('--quantity', type=float, required=True, help='Quantity to trade.')
    parser.add_argument('--price', type=float, help='Price for LIMIT orders (required for LIMIT, ignored for MARKET).')

    args = parser.parse_args()

    logger.info(f"CLI initiated with arguments: {vars(args)}")

    try:
        client_wrapper = BinanceClientWrapper(args.api_key, args.api_secret)

        if args.order_type.upper() == 'MARKET':
            logger.info(f"Attempting to place MARKET order: Symbol={args.symbol}, Side={args.side}, Quantity={args.quantity}")
            response = place_market_order(client_wrapper, args.symbol, args.side, args.quantity)
        elif args.order_type.upper() == 'LIMIT':
            if args.price is None:
                raise ValueError("Price is required for LIMIT orders.")
            logger.info(f"Attempting to place LIMIT order: Symbol={args.symbol}, Side={args.side}, Quantity={args.quantity}, Price={args.price}")
            response = place_limit_order(client_wrapper, args.symbol, args.side, args.quantity, args.price)
        else:
            raise ValueError(f"Unsupported order type: {args.order_type}")

        if response:
            order_id = response.get('orderId', 'N/A')
            status = response.get('status', 'N/A')
            symbol = response.get('symbol', 'N/A')
            side = response.get('side', 'N/A')
            order_type = response.get('type', 'N/A')
            orig_qty = response.get('origQty', 'N/A')
            executed_qty = response.get('executedQty', 'N/A')
            transact_time = response.get('updateTime', 'N/A')

            avg_price = response.get('avgPrice')
            if avg_price is None or float(avg_price) == 0.0:
                if order_type == 'LIMIT':
                    avg_price = response.get('price', 'N/A')
                elif executed_qty != 'N/A' and response.get('cumQuote') is not None and float(executed_qty) > 0:
                    try:
                        avg_price = float(response['cumQuote']) / float(executed_qty)
                    except (ValueError, ZeroDivisionError):
                        avg_price = 'N/A'
                else:
                    avg_price = 'N/A'

            output_message = f"""
--- Order Placed Successfully ---
Order ID: {order_id}
Status: {status}
Symbol: {symbol}
Side: {side}
Type: {order_type}
Original Quantity: {orig_qty}
Executed Quantity: {executed_qty}
Average Price: {avg_price}
Transaction Time: {transact_time}
-----------------------------------"""

            print(output_message)
            logger.info(f"Order placement successful. Details: {output_message.replace('\\n', ' | ')}")
        else:
            print("Order placement failed. Check logs for details.")
            logger.warning("Order placement failed, response was None (likely due to internal error handling). Expected failure details in previous logs.")

    except ValueError as ve:
        logger.error(f"CLI Input Error: {ve}")
        print(f"Error: Invalid input or missing argument. {ve}")
    except BinanceRequestException as bre:
        logger.error(f"Binance API Error: Code={bre.code}, Message={bre.message}. Details: {bre}", exc_info=True)
        print(f"Error: Binance API responded with an error. Code: {bre.code}, Message: {bre.message}. Please check your API keys or order parameters.")
    except Exception as e:
        logger.critical(f"An unexpected error occurred in CLI: {e}", exc_info=True)
        print(f"An unexpected error occurred: {e}. Please check the log file for more details.")

if __name__ == '__main__':
    main()
