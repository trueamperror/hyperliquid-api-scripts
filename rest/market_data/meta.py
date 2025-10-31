import requests
import json
from typing import Dict, Any
from pathlib import Path

BASE_URL = "https://api.hyperliquid.xyz"

def get_meta() -> Dict[str, Any]:
    """
    Get perpetual futures metadata including available assets and their properties.
    
    Returns:
        API response as dictionary containing universe metadata
    """
    url = f"{BASE_URL}/info"
    headers = {"Content-Type": "application/json"}
    
    payload = {
        "type": "meta"
    }
    
    try:
        response = requests.post(url, headers=headers, json=payload)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        raise Exception(f"API request failed: {e}")

if __name__ == "__main__":
    result = get_meta()
    
    response_dir = Path(__file__).parent.parent.parent / "responses" / "rest" / "market_data"
    response_dir.mkdir(parents=True, exist_ok=True)
    
    response_file = response_dir / "meta.json"
    with open(response_file, "w") as f:
        json.dump(result, f, indent=2)
    
    print(json.dumps(result, indent=2))
