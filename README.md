### Binance Futures Trading Bot

This project implements a simplified trading bot for the Binance Futures Testnet (USDT-M). It allows users to place MARKET and LIMIT orders via a command-line interface, complete with input validation, structured logging, and robust error handling.

---

## Project Structure

```
trading_bot/
  bot/
    __init__.py
    client.py        # Binance client wrapper
    orders.py        # Order placement logic
    validators.py    # Input validation
    logging_config.py # Structured logging configuration
  cli.py             # CLI entry point
  README.md
  requirements.txt
  logs/              # Directory for log files (created automatically)
```

---

## Setup Instructions

1.  **Binance Futures Testnet Account & API Credentials**
    *   Go to the Binance Futures Testnet website (e.g., `testnet.binancefuture.com`).
    *   Register or log in. You can often use your existing Binance account credentials.
    *   Navigate to "API Management" or "API Key" section and create a new API Key and Secret Key for Futures trading. Ensure necessary permissions (e.g., 'Enable Futures') are granted.
    *   **Securely save your API Key and Secret Key.** The Secret Key is shown only once.

2.  **Clone the Repository (or setup files manually)**

    ```bash
    git clone <repository-url>
    cd trading_bot
    ```

    If you're using this Colab notebook, the project structure and files have already been created in `/content/trading_bot`.

3.  **Install Dependencies**

    Install the required Python libraries using `pip`:

    ```bash
    pip install -r requirements.txt
    ```

4.  **Set Environment Variables**

    The bot expects your API Key and Secret Key to be set as environment variables. In a local environment, you would typically add these to your shell profile (`.bashrc`, `.zshrc`) or a `.env` file.

    For this Colab environment, you would set them using `os.environ`:

    ```python
    import os
    os.environ['BINANCE_API_KEY'] = 'YOUR_ACTUAL_BINANCE_API_KEY'
    os.environ['BINANCE_API_SECRET'] = 'YOUR_ACTUAL_BINANCE_API_SECRET'
    ```
    **Replace `YOUR_ACTUAL_BINANCE_API_KEY` and `YOUR_ACTUAL_BINANCE_API_SECRET` with your actual testnet credentials.**

---

## How to Run Examples (CLI Usage)

The bot's entry point is `cli.py`, which uses `argparse` to process command-line arguments.

**General Usage:**

```bash
python cli.py --api_key <YOUR_API_KEY> --api_secret <YOUR_API_SECRET> --symbol <SYMBOL> --side <BUY_OR_SELL> --order_type <MARKET_OR_LIMIT> --quantity <QUANTITY> [--price <PRICE_FOR_LIMIT>]
```

**Example 1: Placing a MARKET BUY Order**

To place a market buy order for 0.001 BTCUSDT:

```bash
python cli.py --api_key $BINANCE_API_KEY --api_secret $BINANCE_API_SECRET --symbol BTCUSDT --side BUY --order_type MARKET --quantity 0.001
```

**Example 2: Placing a LIMIT SELL Order**

To place a limit sell order for 0.001 BTCUSDT at a price of 30000:

```bash
python cli.py --api_key $BINANCE_API_KEY --api_secret $BINANCE_API_SECRET --symbol BTCUSDT --side SELL --order_type LIMIT --quantity 0.001 --price 30000
```

**Important Notes:**
*   **`$BINANCE_API_KEY` and `$BINANCE_API_SECRET`** are environment variables. Ensure they are set in your shell session or replaced directly with your actual keys if running outside a context that manages environment variables.
*   **Symbol format:** Typically `BASEQUOTE` (e.g., `BTCUSDT`, `ETHUSDT`).
*   **Side:** Must be `BUY` or `SELL`.
*   **Order Type:** Must be `MARKET` or `LIMIT`.
*   **Quantity:** Must be a positive floating-point number.
*   **Price:** Required only for `LIMIT` orders. Must be a positive floating-point number.

---

## Log Files

The bot generates structured log files in JSON format within the `logs/` directory. Each API request, response, and error is logged, providing detailed insights into the bot's operations. The log file is named `trading_bot.log`.

---

## Assumptions

*   The user has a valid Binance Futures Testnet account and correctly generated API credentials.
*   The provided API Key and Secret Key have the necessary permissions for Futures trading on the testnet.
*   The `python-binance` library correctly handles connection to the Binance Futures Testnet when `testnet=True` is passed to the client.
*   The project structure as defined (`trading_bot/bot/...` and `cli.py` in the root) is maintained for correct module imports.
*   Network connectivity to Binance API servers is stable.
*   **Geographical Restrictions**: It's assumed that the environment where the bot is run is not subject to Binance API access restrictions. During Colab execution, an `APIError(code=0): Service unavailable from a restricted location` was encountered, preventing actual order placement. This indicates a geographical restriction from Binance's side, which is external to the bot's code logic.

---

## Deliverables

The following files are included:

*   `trading_bot/` (entire source code directory)
*   `trading_bot/README.md` (this file)
*   `trading_bot/requirements.txt`
*   `trading_bot/logs/trading_bot.log` (generated log file from test runs, containing attempts to place MARKET and LIMIT orders, and demonstrating error handling).