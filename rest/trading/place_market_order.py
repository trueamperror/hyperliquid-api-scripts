import json
from typing import Dict, Any
from pathlib import Path
import eth_account
from eth_account.signers.local import LocalAccount
from hyperliquid.exchange import Exchange
from hyperliquid.info import Info

BASE_URL = "https://api.hyperliquid.xyz"

def load_config() -> Dict[str, Any]:
    """Load configuration from config.json"""
    config_path = Path(__file__).parent.parent.parent / "config.json"
    with open(config_path, "r") as f:
        return json.load(f)

def place_market_order(coin: str, is_buy: bool, sz: float) -> Dict[str, Any]:
    """
    Place a market order on Hyperliquid exchange.
    
    Args:
        coin: Asset symbol (e.g., "BTC", "ETH")
        is_buy: True for buy, False for sell
        sz: Order size
        
    Returns:
        API response
    """
    config = load_config()
    account: LocalAccount = eth_account.Account.from_key(config["secret_key"])
    address = config["account_address"]
    
    exchange = Exchange(account, BASE_URL, account_address=address)
    
    try:
        result = exchange.market_open(coin, is_buy, sz, slippage=0.05)
        return result
    except Exception as e:
        raise Exception(f"Market order placement failed: {e}")

if __name__ == "__main__":
    result = place_market_order("PURR", False, 100.0)
    
    response_dir = Path(__file__).parent.parent.parent / "responses" / "rest" / "trading"
    response_dir.mkdir(parents=True, exist_ok=True)
    
    response_file = response_dir / "place_market_order.json"
    with open(response_file, "w") as f:
        json.dump(result, f, indent=2)
    
    print(json.dumps(result, indent=2))
