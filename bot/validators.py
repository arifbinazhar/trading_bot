
import re

def validate_symbol(symbol: str) -> None:
    """Validates if the provided symbol is a non-empty string and conforms to a basic crypto pair pattern."""
    if not isinstance(symbol, str) or not symbol.strip():
        raise ValueError("Symbol cannot be empty.")
    if not re.fullmatch(r'^[A-Z]{2,}[A-Z]{3,4}$', symbol.strip().upper()):
        raise ValueError(f"Invalid symbol format: {symbol}. Expected format like BTCUSDT.")

def validate_side(side: str) -> None:
    """Validates if the provided side is either 'BUY' or 'SELL'."""
    valid_sides = {'BUY', 'SELL'}
    if not isinstance(side, str) or side.upper() not in valid_sides:
        raise ValueError(f"Invalid side: {side}. Must be 'BUY' or 'SELL'.")

def validate_order_type(order_type: str) -> None:
    """Validates if the provided order type is 'MARKET' or 'LIMIT'."""
    valid_order_types = {'MARKET', 'LIMIT'}
    if not isinstance(order_type, str) or order_type.upper() not in valid_order_types:
        raise ValueError(f"Invalid order type: {order_type}. Must be 'MARKET' or 'LIMIT'.")

def validate_quantity(quantity: float) -> None:
    """Validates if the quantity is a positive number."""
    if not isinstance(quantity, (int, float)) or quantity <= 0:
        raise ValueError(f"Invalid quantity: {quantity}. Quantity must be a positive number.")

def validate_price(price: float, order_type: str) -> None:
    """Validates if the price is a positive number for LIMIT orders. Ignores price for MARKET orders."""
    if order_type.upper() == 'LIMIT':
        if not isinstance(price, (int, float)) or price <= 0:
            raise ValueError(f"Invalid price: {price}. Price must be a positive number for LIMIT orders.")
    elif order_type.upper() == 'MARKET':
        pass # Price is not required for MARKET orders
    else:
        raise ValueError(f"Unknown order type: {order_type}. Price validation failed.")
