
import os
from binance.client import Client
from binance.exceptions import BinanceRequestException
from bot.logging_config import setup_logging

class BinanceClientWrapper:
    def __init__(self, api_key: str, api_secret: str):
        self.logger = setup_logging()
        self.api_key = api_key
        self.api_secret = api_secret

        try:
            # Use testnet=True for Binance Futures Testnet
            self.client = Client(api_key, api_secret, testnet=True)
            self.logger.info("Binance Futures Testnet Client initialized successfully.")
        except BinanceRequestException as e:
            self.logger.critical(f"Binance API Error during client initialization (Code: {e.code}, Message: {e.message}): {e}", exc_info=True)
            raise
        except Exception as e:
            self.logger.critical(f"Failed to initialize Binance Futures Testnet Client due to an unexpected error: {e}", exc_info=True)
            raise

    def get_futures_account_balance(self):
        self.logger.info("Attempting to fetch futures account balance.")
        try:
            balance = self.client.futures_account_balance()
            self.logger.info(f"Successfully fetched futures account balance.")
            return balance
        except BinanceRequestException as e:
            self.logger.error(f"Binance API Error fetching futures account balance (Code: {e.code}, Message: {e.message}): {e}", exc_info=True)
            return None
        except Exception as e:
            self.logger.error(f"An unexpected error occurred while fetching futures account balance: {e}", exc_info=True)
            return None

    def make_request(self, method: str, path: str, params: dict = None):
        if params is None:
            params = {}

        self.logger.info(f"Making API request: Method={method}, Path={path}, Params={params}")

        try:
            # This is an illustrative example using an internal method for generic signed requests.
            # In practice, for python-binance, you would typically call specific client methods
            # like self.client.futures_create_order() or self.client.futures_get_all_orders().
            # This _request_futures method is not part of the public API and may change.
            response = self.client._request_futures(method, path, params)
            self.logger.info(f"API request successful for Path={path}.")
            return response
        except BinanceRequestException as e:
            self.logger.error(f"Binance API Error during request (Method={method}, Path={path}, Code: {e.code}, Message: {e.message}): {e}", exc_info=True)
            raise
        except Exception as e:
            self.logger.error(f"An unexpected error occurred during API request (Method={method}, Path={path}): {e}", exc_info=True)
            raise

