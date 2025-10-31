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

def update_leverage(coin: str, leverage: int, is_cross: bool = True) -> Dict[str, Any]:
    """
    Update leverage for a specific asset.
    
    Args:
        coin: Asset symbol (e.g., "BTC", "ETH")
        leverage: Leverage value (e.g., 1, 5, 10, 20)
        is_cross: True for cross margin, False for isolated margin
        
    Returns:
        API response
    """
    config = load_config()
    account: LocalAccount = eth_account.Account.from_key(config["secret_key"])
    address = config["account_address"]
    
    exchange = Exchange(account, BASE_URL, account_address=address)
    
    try:
        result = exchange.update_leverage(leverage, coin, is_cross=is_cross)
        return result
    except Exception as e:
        raise Exception(f"Leverage update failed: {e}")

if __name__ == "__main__":
    result = update_leverage("ETH", 5, is_cross=True)
    
    response_dir = Path(__file__).parent.parent.parent / "responses" / "rest" / "trading"
    response_dir.mkdir(parents=True, exist_ok=True)
    
    response_file = response_dir / "update_leverage.json"
    with open(response_file, "w") as f:
        json.dump(result, f, indent=2)
    
    print(json.dumps(result, indent=2))
