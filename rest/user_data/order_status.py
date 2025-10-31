import requests
import json
from typing import Dict, Any
from pathlib import Path

BASE_URL = "https://api.hyperliquid.xyz"

def get_order_status(user: str, oid: int) -> Dict[str, Any]:
    """
    Get status of a specific order.
    
    Args:
        user: User address to query
        oid: Order ID
        
    Returns:
        API response containing order status
    """
    url = f"{BASE_URL}/info"
    headers = {"Content-Type": "application/json"}
    
    payload = {
        "type": "orderStatus",
        "user": user,
        "oid": oid
    }
    
    try:
        response = requests.post(url, headers=headers, json=payload)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        raise Exception(f"API request failed: {e}")

if __name__ == "__main__":
    config_path = Path(__file__).parent.parent.parent / "config.json"
    with open(config_path, "r") as f:
        config = json.load(f)
    
    user_address = config["account_address"]
    test_oid = 0
    
    result = get_order_status(user_address, test_oid)
    
    response_dir = Path(__file__).parent.parent.parent / "responses" / "rest" / "user_data"
    response_dir.mkdir(parents=True, exist_ok=True)
    
    response_file = response_dir / "order_status.json"
    with open(response_file, "w") as f:
        json.dump(result, f, indent=2)
    
    print(json.dumps(result, indent=2))
