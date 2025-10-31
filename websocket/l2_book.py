import asyncio
import websockets
import json
import ssl
from typing import Dict, Any
from pathlib import Path

WS_URL = "wss://api.hyperliquid.xyz/ws"

async def subscribe_l2_book(coin: str, duration: int = 10) -> None:
    """
    Subscribe to L2 order book channel for a specific coin.
    
    Args:
        coin: Asset symbol (e.g., "BTC", "ETH")
        duration: How long to listen in seconds
    """
    subscription = {
        "method": "subscribe",
        "subscription": {
            "type": "l2Book",
            "coin": coin
        }
    }
    
    messages = []
    
    ssl_context = ssl.create_default_context()
    ssl_context.check_hostname = False
    ssl_context.verify_mode = ssl.CERT_NONE
    
    try:
        async with websockets.connect(WS_URL, ssl=ssl_context) as ws:
            await ws.send(json.dumps(subscription))
            print(f"Subscribed to L2 book for {coin}")
            
            end_time = asyncio.get_event_loop().time() + duration
            
            while asyncio.get_event_loop().time() < end_time:
                try:
                    msg = await asyncio.wait_for(ws.recv(), timeout=1.0)
                    data = json.loads(msg)
                    messages.append(data)
                    print(json.dumps(data, indent=2))
                except asyncio.TimeoutError:
                    continue
                    
    except Exception as e:
        raise Exception(f"WebSocket connection failed: {e}")
    
    response_dir = Path(__file__).parent.parent.parent / "responses" / "websocket"
    response_dir.mkdir(parents=True, exist_ok=True)
    
    response_file = response_dir / "l2_book.json"
    with open(response_file, "w") as f:
        json.dump(messages, f, indent=2)

if __name__ == "__main__":
    asyncio.run(subscribe_l2_book("BTC", duration=10))
