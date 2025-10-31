import requests
import json
from typing import Dict, Any
from pathlib import Path

BASE_URL = "https://api.hyperliquid.xyz"

def get_candle_snapshot(coin: str, interval: str, start_time: int, end_time: int) -> Dict[str, Any]:
    """
    Get candlestick data snapshot for a specific perpetual futures asset.
    
    Args:
        coin: Asset symbol (e.g., "BTC", "ETH")
        interval: Candle interval (e.g., "1m", "5m", "15m", "1h", "4h", "1d")
        start_time: Start timestamp in milliseconds
        end_time: End timestamp in milliseconds
        
    Returns:
        API response containing candlestick data
    """
    url = f"{BASE_URL}/info"
    headers = {"Content-Type": "application/json"}
    
    payload = {
        "type": "candleSnapshot",
        "req": {
            "coin": coin,
            "interval": interval,
            "startTime": start_time,
            "endTime": end_time
        }
    }
    
    try:
        response = requests.post(url, headers=headers, json=payload)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        raise Exception(f"API request failed: {e}")

if __name__ == "__main__":
    import time
    
    end_time = int(time.time() * 1000)
    start_time = end_time - (24 * 60 * 60 * 1000)
    
    result = get_candle_snapshot("BTC", "1h", start_time, end_time)
    
    response_dir = Path(__file__).parent.parent.parent / "responses" / "rest" / "market_data"
    response_dir.mkdir(parents=True, exist_ok=True)
    
    response_file = response_dir / "candle_snapshot.json"
    with open(response_file, "w") as f:
        json.dump(result, f, indent=2)
    
    print(json.dumps(result, indent=2))
