import asyncio
import websockets
import json
import ssl
import time
from typing import Dict, Any
from pathlib import Path
import eth_account
from eth_account.signers.local import LocalAccount
from eth_account.messages import encode_defunct

WS_URL = "wss://api.hyperliquid.xyz/ws"

def load_config() -> Dict[str, Any]:
    """Load configuration from config.json"""
    config_path = Path(__file__).parent.parent.parent / "config.json"
    with open(config_path, "r") as f:
        return json.load(f)

async def subscribe_user_fills(duration: int = 60) -> None:
    """
    Subscribe to user fills (private channel).
    
    Args:
        duration: How long to listen in seconds
    """
    config = load_config()
    account: LocalAccount = eth_account.Account.from_key(config["secret_key"])
    user_address = config["account_address"]
    
    nonce = int(time.time() * 1000)
    
    message = encode_defunct(text=f"{nonce}")
    signature = account.sign_message(message)
    
    subscription = {
        "method": "subscribe",
        "subscription": {
            "type": "userFills",
            "user": user_address
        }
    }
    
    messages = []
    
    ssl_context = ssl.create_default_context()
    ssl_context.check_hostname = False
    ssl_context.verify_mode = ssl.CERT_NONE
    
    try:
        async with websockets.connect(WS_URL, ssl=ssl_context) as ws:
            await ws.send(json.dumps(subscription))
            print(f"Subscribed to user fills for {user_address}")
            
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
    
    response_file = response_dir / "user_fills.json"
    with open(response_file, "w") as f:
        json.dump(messages, f, indent=2)

if __name__ == "__main__":
    asyncio.run(subscribe_user_fills(duration=10))
