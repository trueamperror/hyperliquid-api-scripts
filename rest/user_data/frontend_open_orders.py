import requests
import json
from typing import Dict, Any
from pathlib import Path

BASE_URL = "https://api.hyperliquid.xyz"

def get_frontend_open_orders(user: str) -> Dict[str, Any]:
    """
    Get all open orders for a user.
    
    Args:
        user: User address to query
        
    Returns:
        API response containing open orders
    """
    url = f"{BASE_URL}/info"
    headers = {"Content-Type": "application/json"}
    
    payload = {
        "type": "frontendOpenOrders",
        "user": user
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
    result = get_frontend_open_orders(user_address)
    
    response_dir = Path(__file__).parent.parent.parent / "responses" / "rest" / "user_data"
    response_dir.mkdir(parents=True, exist_ok=True)
    
    response_file = response_dir / "frontend_open_orders.json"
    with open(response_file, "w") as f:
        json.dump(result, f, indent=2)
    
    print(json.dumps(result, indent=2))
