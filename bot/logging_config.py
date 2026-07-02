import logging
import os

def setup_logging():
    logger = logging.getLogger("TradingBot")
    logger.setLevel(logging.DEBUG)
    
    if logger.handlers:
        return logger

    # Ensure logs directory exists automatically
    os.makedirs("logs", exist_ok=True)
    
    # File handler: Captures everything (including raw API data for debugging)
    file_handler = logging.FileHandler("logs/trading.log")
    file_handler.setLevel(logging.DEBUG)
    file_formatter = logging.Formatter('%(asctime)s - %(levelname)s - [%(filename)s:%(lineno)d] - %(message)s')
    file_handler.setFormatter(file_formatter)
    
    # Stream/Console handler: Keeps your terminal window clean
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)
    console_formatter = logging.Formatter('%(levelname)s: %(message)s')
    console_handler.setFormatter(console_formatter)
    
    logger.addHandler(file_handler)
    logger.addHandler(console_handler)
    return logger

logger = setup_logging()