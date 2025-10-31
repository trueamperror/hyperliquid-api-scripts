import requests
import json
from typing import Dict, Any
from pathlib import Path

BASE_URL = "https://api.hyperliquid.xyz"

def get_l2_book(coin: str) -> Dict[str, Any]:
    """
    Get L2 order book for a specific perpetual futures asset.
    
    Args:
        coin: Asset symbol (e.g., "BTC", "ETH")
        
    Returns:
        API response containing L2 order book data
    """
    url = f"{BASE_URL}/info"
    headers = {"Content-Type": "application/json"}
    
    payload = {
        "type": "l2Book",
        "coin": coin
    }
    
    try:
        response = requests.post(url, headers=headers, json=payload)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        raise Exception(f"API request failed: {e}")

if __name__ == "__main__":
    test_coin = "BTC"
    result = get_l2_book(test_coin)
    
    response_dir = Path(__file__).parent.parent.parent / "responses" / "rest" / "market_data"
    response_dir.mkdir(parents=True, exist_ok=True)
    
    response_file = response_dir / "l2_book.json"
    with open(response_file, "w") as f:
        json.dump(result, f, indent=2)
    
    print(json.dumps(result, indent=2))
