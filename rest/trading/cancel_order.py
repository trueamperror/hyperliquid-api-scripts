import json
from typing import Dict, Any
from pathlib import Path
import eth_account
from eth_account.signers.local import LocalAccount
from hyperliquid.exchange import Exchange

BASE_URL = "https://api.hyperliquid.xyz"

def load_config() -> Dict[str, Any]:
    """Load configuration from config.json"""
    config_path = Path(__file__).parent.parent.parent / "config.json"
    with open(config_path, "r") as f:
        return json.load(f)

def cancel_order(coin: str, oid: int) -> Dict[str, Any]:
    """
    Cancel an order by order ID.
    
    Args:
        coin: Asset symbol (e.g., "BTC", "ETH")
        oid: Order ID to cancel
        
    Returns:
        API response
    """
    config = load_config()
    account: LocalAccount = eth_account.Account.from_key(config["secret_key"])
    address = config["account_address"]
    
    exchange = Exchange(account, BASE_URL, account_address=address)
    
    try:
        result = exchange.cancel(coin, oid)
        return result
    except Exception as e:
        raise Exception(f"Order cancellation failed: {e}")

if __name__ == "__main__":
    test_oid = 0
    
    result = cancel_order("ETH", test_oid)
    
    response_dir = Path(__file__).parent.parent.parent / "responses" / "rest" / "trading"
    response_dir.mkdir(parents=True, exist_ok=True)
    
    response_file = response_dir / "cancel_order.json"
    with open(response_file, "w") as f:
        json.dump(result, f, indent=2)
    
    print(json.dumps(result, indent=2))
