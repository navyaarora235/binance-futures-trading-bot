from typing import Dict, Any
from bot.client import BinanceFuturesClient
from bot.validators import validate_inputs
from bot.logging_config import logger

def execute_order_pipeline(client: BinanceFuturesClient, symbol: str, side: str, order_type: str, quantity: float, price: float = None) -> Dict[str, Any]:
    """Orchestrates local parameter validation and pipeline execution."""
    logger.info(f"Initiating pipeline for {side} {order_type} execution on token pair {symbol}...")
    
    # 1. Local Validation Boundary Check
    v_symbol, v_side, v_type, v_quantity, v_price = validate_inputs(symbol, side, order_type, quantity, price)
    
    # Print a clean, formatted terminal Request Summary for the user
    print("\n" + "="*40)
    print("      ORDER REQUEST SUMMARY")
    print("="*40)
    print(f"Asset Pair : {v_symbol}")
    print(f"Action Side: {v_side}")
    print(f"Order Type : {v_type}")
    print(f"Quantity   : {v_quantity}")
    if v_type == "LIMIT":
        print(f"Limit Price: {v_price}")
    print("="*40 + "\n")
    
    # 2. Network Client Transmission Execution
    res = client.place_order(v_symbol, v_side, v_type, v_quantity, v_price)
    
    logger.info(f"Order execution finalized successfully. OrderID: {res.get('orderId')}")
    return res