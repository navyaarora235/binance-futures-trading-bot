def validate_inputs(symbol: str, side: str, order_type: str, quantity: float, price: float = None):
    """Executes local validation rules before wasting network resources."""
    if not symbol or not isinstance(symbol, str):
        raise ValueError("Symbol must be a valid non-empty string (e.g., BTCUSDT).")
        
    clean_side = side.upper()
    if clean_side not in ["BUY", "SELL"]:
        raise ValueError(f"Invalid side '{side}'. Must be either 'BUY' or 'SELL'.")
        
    clean_type = order_type.upper()
    if clean_type not in ["MARKET", "LIMIT"]:
        raise ValueError(f"Invalid order type '{order_type}'. Must be 'MARKET' or 'LIMIT'.")
        
    if quantity <= 0:
        raise ValueError(f"Quantity must be strictly positive. Provided: {quantity}")
        
    if clean_type == "LIMIT":
        if price is None or price <= 0:
            raise ValueError("Price is mandatory and must be greater than zero for LIMIT orders.")
            
    return symbol.upper(), clean_side, clean_type, quantity, price