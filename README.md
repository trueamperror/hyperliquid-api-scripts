# Hyperliquid API Scripts

Production-ready Python scripts for Hyperliquid API. All tested on mainnet.

## Structure

```
rest/
  market_data/    # 8 public endpoints
  user_data/      # 8 private endpoints  
  trading/        # 5 trading operations
websocket/        # 4 channels
responses/        # Real API responses
```

## Setup

```bash
pip install requests eth-account eth-abi websockets hyperliquid-python-sdk
cp config.example.json config.json
# Edit config.json with your keys
```

## Usage

```bash
# Public data
python rest/market_data/meta.py
python rest/market_data/l2_book.py

# Private data (requires config)
python rest/user_data/clearinghouse_state.py
python rest/user_data/user_fills.py

# Trading
python rest/trading/place_limit_order.py
python rest/trading/update_leverage.py

# WebSocket
python websocket/trades.py
python websocket/user_fills.py
```

## Config

```json
{
  "secret_key": "0x...",
  "account_address": "0x...",
  "base_url": "https://api.hyperliquid.xyz"
}
```

## Scripts

**Market Data** (public)
- `meta.py` - perpetual futures metadata
- `spot_meta.py` - spot metadata
- `all_mids.py` - mid prices
- `l2_book.py` - order book L2
- `candle_snapshot.py` - historical candles
- `funding_history.py` - funding rates
- `meta_and_asset_ctxs.py` - metadata + contexts
- `spot_meta_and_asset_ctxs.py` - spot metadata + contexts

**User Data** (private)
- `clearinghouse_state.py` - balance & positions
- `spot_clearinghouse_state.py` - spot balances
- `frontend_open_orders.py` - open orders
- `user_fills.py` - recent fills
- `user_fills_by_time.py` - fills by time range
- `user_rate_limit.py` - rate limits
- `order_status.py` - order status by OID
- `historical_orders.py` - order history

**Trading** (private)
- `place_market_order.py` - market order
- `place_limit_order.py` - limit order
- `cancel_order.py` - cancel by OID
- `cancel_by_cloid.py` - cancel by client OID
- `update_leverage.py` - set leverage

**WebSocket**
- `trades.py` - trade stream
- `l2_book.py` - order book updates
- `candle.py` - candle updates
- `user_fills.py` - user fill stream (private)

## Notes

- Each script is standalone
- All paths relative to script location
- Real responses saved in `responses/`
- `config.json` gitignored by default

## Links

- [API Docs](https://hyperliquid.gitbook.io/hyperliquid-docs/)
- [Python SDK](https://github.com/hyperliquid-dex/hyperliquid-python-sdk)
