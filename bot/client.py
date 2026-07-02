import time
import hmac
import hashlib
import requests
from typing import Dict, Any
from bot.logging_config import logger

class BinanceFuturesClient:
    def __init__(self, api_key: str, api_secret: str, base_url: str = "https://testnet.binancefuture.com"):
        self.api_key = api_key
        self.api_secret = api_secret
        self.base_url = base_url
        self.headers = {"X-MBX-APIKEY": self.api_key}

    def _generate_signature(self, query_string: str) -> str:
        return hmac.new(
            self.api_secret.encode('utf-8'),
            query_string.encode('utf-8'),
            hashlib.sha256
        ).hexdigest()

    def place_order(self, symbol: str, side: str, order_type: str, quantity: float, price: float = None) -> Dict[str, Any]:
        endpoint = f"{self.base_url}/fapi/v1/order"
        
        # Build raw parameter payload
        params: Dict[str, Any] = {
            "symbol": symbol,
            "side": side,
            "type": order_type,
            "quantity": str(quantity),
            "timestamp": int(time.time() * 1000),
            "recvWindow": 5000
        }
        
        if order_type == "LIMIT":
            params["price"] = str(price)
            params["timeInForce"] = "GTC"  # Good 'Till Cancelled is a mandatory parameter for standard limit orders

        # Format and Cryptographically Sign payload query string
        query_string = "&".join([f"{k}={v}" for k, v in params.items()])
        signature = self._generate_signature(query_string)
        query_string += f"&signature={signature}"
        
        full_url = f"{endpoint}?{query_string}"
        
        logger.debug(f"Sending POST request with string parameters: {query_string.replace(self.api_secret, 'SECRET_MASKED')}")
        
        try:
            response = requests.post(full_url, headers=self.headers, timeout=10)
            raw_content = response.text
            logger.debug(f"Raw HTTP Response Code: {response.status_code} | Body: {raw_content}")
            
            response_json = response.json()
            if response.status_code != 200:
                error_msg = response_json.get("msg", "Unknown Exchange Error")
                error_code = response_json.get("code", "N/A")
                raise RuntimeError(f"Binance API Error [{error_code}]: {error_msg}")
                
            return response_json
            
        except requests.exceptions.Timeout:
            logger.error("Network timeout occurred while communicating with Binance.")
            raise ConnectionError("Network connection timed out. Please check your network stability.")
        except requests.exceptions.ConnectionError:
            logger.error("Failed to establish a network connection to Binance host.")
            raise ConnectionError("Network unreachable. Failed to connect to host endpoint.")