import requests
import json
from typing import Dict, Any
from pathlib import Path

BASE_URL = "https://api.hyperliquid.xyz"

def get_user_fills_by_time(user: str, start_time: int, end_time: int) -> Dict[str, Any]:
    """
    Get user fills filtered by time range.
    
    Args:
        user: User address to query
        start_time: Start timestamp in milliseconds
        end_time: End timestamp in milliseconds
        
    Returns:
        API response containing user fills in time range
    """
    url = f"{BASE_URL}/info"
    headers = {"Content-Type": "application/json"}
    
    payload = {
        "type": "userFillsByTime",
        "user": user,
        "startTime": start_time,
        "endTime": end_time
    }
    
    try:
        response = requests.post(url, headers=headers, json=payload)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        raise Exception(f"API request failed: {e}")

if __name__ == "__main__":
    import time
    
    config_path = Path(__file__).parent.parent.parent / "config.json"
    with open(config_path, "r") as f:
        config = json.load(f)
    
    user_address = config["account_address"]
    
    end_time = int(time.time() * 1000)
    start_time = end_time - (7 * 24 * 60 * 60 * 1000)
    
    result = get_user_fills_by_time(user_address, start_time, end_time)
    
    response_dir = Path(__file__).parent.parent.parent / "responses" / "rest" / "user_data"
    response_dir.mkdir(parents=True, exist_ok=True)
    
    response_file = response_dir / "user_fills_by_time.json"
    with open(response_file, "w") as f:
        json.dump(result, f, indent=2)
    
    print(json.dumps(result, indent=2))
