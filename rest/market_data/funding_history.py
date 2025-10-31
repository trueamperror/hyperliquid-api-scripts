import requests
import json
from typing import Dict, Any, Optional
from pathlib import Path

BASE_URL = "https://api.hyperliquid.xyz"

def get_funding_history(coin: str, start_time: int, end_time: Optional[int] = None) -> Dict[str, Any]:
    """
    Get funding rate history for a specific perpetual futures asset.
    
    Args:
        coin: Asset symbol (e.g., "BTC", "ETH")
        start_time: Start timestamp in milliseconds
        end_time: End timestamp in milliseconds (optional)
        
    Returns:
        API response containing funding rate history
    """
    url = f"{BASE_URL}/info"
    headers = {"Content-Type": "application/json"}
    
    payload = {
        "type": "fundingHistory",
        "coin": coin,
        "startTime": start_time
    }
    
    if end_time is not None:
        payload["endTime"] = end_time
    
    try:
        response = requests.post(url, headers=headers, json=payload)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        raise Exception(f"API request failed: {e}")

if __name__ == "__main__":
    import time
    
    end_time = int(time.time() * 1000)
    start_time = end_time - (7 * 24 * 60 * 60 * 1000)
    
    result = get_funding_history("BTC", start_time, end_time)
    
    response_dir = Path(__file__).parent.parent.parent / "responses" / "rest" / "market_data"
    response_dir.mkdir(parents=True, exist_ok=True)
    
    response_file = response_dir / "funding_history.json"
    with open(response_file, "w") as f:
        json.dump(result, f, indent=2)
    
    print(json.dumps(result, indent=2))
