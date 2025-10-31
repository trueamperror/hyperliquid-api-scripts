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

def place_limit_order(coin: str, is_buy: bool, sz: float, limit_px: float, reduce_only: bool = False) -> Dict[str, Any]:
    """
    Place a limit order on Hyperliquid exchange.
    
    Args:
        coin: Asset symbol (e.g., "BTC", "ETH")
        is_buy: True for buy, False for sell
        sz: Order size
        limit_px: Limit price
        reduce_only: If True, order can only reduce position
        
    Returns:
        API response
    """
    config = load_config()
    account: LocalAccount = eth_account.Account.from_key(config["secret_key"])
    address = config["account_address"]
    
    exchange = Exchange(account, BASE_URL, account_address=address)
    
    try:
        result = exchange.order(coin, is_buy, sz, limit_px, {"limit": {"tif": "Gtc"}}, reduce_only=reduce_only)
        return result
    except Exception as e:
        raise Exception(f"Order placement failed: {e}")

if __name__ == "__main__":
    config = load_config()
    info = Info(BASE_URL, skip_ws=True)
    user_state = info.user_state(config["account_address"])
    
    print("Current positions:")
    print(json.dumps(user_state["assetPositions"], indent=2))
    
    result = place_limit_order("ETH", True, 0.01, 1000.0, reduce_only=False)
    
    response_dir = Path(__file__).parent.parent.parent / "responses" / "rest" / "trading"
    response_dir.mkdir(parents=True, exist_ok=True)
    
    response_file = response_dir / "place_limit_order.json"
    with open(response_file, "w") as f:
        json.dump(result, f, indent=2)
    
    print("\nOrder result:")
    print(json.dumps(result, indent=2))
    
    if result["status"] == "ok":
        status = result["response"]["data"]["statuses"][0]
        if "resting" in status:
            oid = status["resting"]["oid"]
            print(f"\nCancelling order {oid}...")
            cancel_result = Exchange(eth_account.Account.from_key(config["secret_key"]), BASE_URL, account_address=config["account_address"]).cancel("ETH", oid)
            print("Cancel result:")
            print(json.dumps(cancel_result, indent=2))

