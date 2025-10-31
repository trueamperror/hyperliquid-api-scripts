import requests
import json
from typing import Dict, Any
from pathlib import Path

BASE_URL = "https://api.hyperliquid.xyz"

def get_all_mids() -> Dict[str, Any]:
    """
    Get mid prices for all perpetual futures assets.
    
    Returns:
        API response containing mid prices for all assets
    """
    url = f"{BASE_URL}/info"
    headers = {"Content-Type": "application/json"}
    
    payload = {
        "type": "allMids"
    }
    
    try:
        response = requests.post(url, headers=headers, json=payload)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        raise Exception(f"API request failed: {e}")

if __name__ == "__main__":
    result = get_all_mids()
    
    response_dir = Path(__file__).parent.parent.parent / "responses" / "rest" / "market_data"
    response_dir.mkdir(parents=True, exist_ok=True)
    
    response_file = response_dir / "all_mids.json"
    with open(response_file, "w") as f:
        json.dump(result, f, indent=2)
    
    print(json.dumps(result, indent=2))
