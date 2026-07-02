import os
import sys
import typer
import questionary
from typing import Optional
from dotenv import load_dotenv

load_dotenv()  # Pull configurations from our local .env file

from bot.client import BinanceFuturesClient
from bot.orders import execute_order_pipeline
from bot.logging_config import logger

app = typer.Typer(help="Binance Futures Testnet Trading Engine Core CLI Interface.")

def get_interactive_inputs():
    """Bonus UX: Interactive dynamic menus fallback when args are skipped."""
    print("\n--- Interactive Trade Configuration Console ---")
    symbol = questionary.text("Enter Token Symbol (e.g., BTCUSDT):", default="BTCUSDT").ask()
    side = questionary.select("Select Transaction Side:", choices=["BUY", "SELL"]).ask()
    order_type = questionary.select("Select Execution Type:", choices=["MARKET", "LIMIT"]).ask()
    quantity = questionary.text("Enter Order Quantity (e.g., 0.005):").ask()
    
    price = None
    if order_type == "LIMIT":
        price = questionary.text("Enter Target Limit Price:").ask()
        
    return symbol, side, order_type, quantity, price

@app.command()
def route_trade_execution(
    symbol: Optional[str] = typer.Option(None, "--symbol", "-s", help="Contract pair symbol asset string (e.g. BTCUSDT)"),
    side: Optional[str] = typer.Option(None, "--side", "-d", help="Execution directional parameter: BUY | SELL"),
    order_type: Optional[str] = typer.Option(None, "--type", "-t", help="Order execution logic type: MARKET | LIMIT"),
    quantity: Optional[float] = typer.Option(None, "--qty", "-q", help="Execution structural size volume"),
    price: Optional[float] = typer.Option(None, "--price", "-p", help="Target processing limit evaluation constraint price metrics")
):
    """Executes trades via explicit CLI flags or drops back into interactive menus."""
    
    # Trigger Interactive Wizard if user executes base script with zero arguments
    if not symbol and not side and not order_type and not quantity:
        try:
            raw_s, raw_d, raw_t, raw_q, raw_p = get_interactive_inputs()
            symbol = raw_s
            side = raw_d
            order_type = raw_t
            quantity = float(raw_q) if raw_q else 0.0
            price = float(raw_p) if raw_p else None
        except Exception as e:
            logger.error(f"Failed to read prompt configurations: {str(e)}")
            print(f"[-] Interactive Setup Failed: {e}")
            raise typer.Exit(code=1)

    # Credentials Verification Check
    api_key = os.getenv("BINANCE_API_KEY")
    api_secret = os.getenv("BINANCE_API_SECRET")
    
    if not api_key or not api_secret or "actual" in api_key:
        logger.error("Execution failed: Missing authentic tokens in environment.")
        print("[-] System Execution Error: Cryptographic credentials missing or left as default placeholders.")
        print("    Please replace the placeholders inside your local `.env` file with your actual Binance Testnet keys.")
        raise typer.Exit(code=1)

    try:
        client = BinanceFuturesClient(api_key=api_key, api_secret=api_secret)
        response = execute_order_pipeline(client, symbol, side, order_type, quantity, price)
        
        # Format and Display Structured Response Metrics
        print("\n" + "✓"*40)
        print("      TRANSACTION SUCCESS DETAILS")
        print("✓"*40)
        print(f"Order Identification ID : {response.get('orderId')}")
        print(f"Current Pipeline Status : {response.get('status')}")
        print(f"Executed Volume Size    : {response.get('executedQty')}")
        print(f"Average Transacted Price: {response.get('avgPrice', '0.00000')}")
        print("✓"*40 + "\n")
        
    except ValueError as val_err:
        logger.error(f"Local parameters constraint processing error encountered: {str(val_err)}")
        print(f"\n[-] Operational Validation Halt: {val_err}\n")
        raise typer.Exit(code=1)
    except Exception as exc:
        logger.error(f"Execution pipeline halted via fatal runtime crash exception: {str(exc)}")
        print(f"\n[-] Execution Lifecycle Error Failure: {exc}\n")
        raise typer.Exit(code=1)

if __name__ == "__main__":
    app()