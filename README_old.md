# Hyperliquid API Library

Библиотека Python-скриптов для работы с Hyperliquid API. Каждый скрипт автономен, протестирован и содержит реальные ответы от биржи.

## Структура проекта

```
hyperliquid/
├── rest/
│   ├── market_data/          # Публичные данные рынка
│   │   ├── meta.py
│   │   ├── meta_and_asset_ctxs.py
│   │   ├── spot_meta.py
│   │   ├── spot_meta_and_asset_ctxs.py
│   │   ├── all_mids.py
│   │   ├── l2_book.py
│   │   ├── candle_snapshot.py
│   │   └── funding_history.py
│   ├── user_data/            # Приватные данные пользователя
│   │   ├── clearinghouse_state.py
│   │   ├── spot_clearinghouse_state.py
│   │   ├── frontend_open_orders.py
│   │   ├── user_fills.py
│   │   ├── user_fills_by_time.py
│   │   ├── user_rate_limit.py
│   │   ├── order_status.py
│   │   └── historical_orders.py
│   └── trading/              # Торговые операции
│       ├── place_market_order.py
│       ├── place_limit_order.py
│       ├── cancel_order.py
│       ├── cancel_by_cloid.py
│       └── update_leverage.py
├── websocket/                # WebSocket каналы
│   ├── trades.py
│   ├── l2_book.py
│   ├── candle.py
│   └── user_fills.py
└── responses/                # Сохранённые ответы API
    ├── rest/
    │   ├── market_data/
    │   ├── user_data/
    │   └── trading/
    └── websocket/
```

## Требования

- Python 3.9+
- Зависимости:
  ```bash
  pip install requests eth-account eth-abi websockets hyperliquid-python-sdk
  ```

## Конфигурация

Создайте файл `config.json` в корневой директории:

```json
{
  "secret_key": "0x...",
  "account_address": "0x...",
  "base_url": "https://api.hyperliquid.xyz",
  "environment": "mainnet"
}
```

## Использование

### REST API - Market Data

Публичные эндпоинты не требуют авторизации:

```bash
# Получить метаданные perpetual futures
python rest/market_data/meta.py

# Получить книгу ордеров L2
python rest/market_data/l2_book.py

# Получить все средние цены
python rest/market_data/all_mids.py
```

### REST API - User Data

Приватные эндпоинты требуют настройки config.json:

```bash
# Получить состояние счёта
python rest/user_data/clearinghouse_state.py

# Получить открытые ордера
python rest/user_data/frontend_open_orders.py

# Получить историю исполнений
python rest/user_data/user_fills.py
```

### REST API - Trading

Торговые операции работают с реальными средствами:

```bash
# Разместить лимитный ордер (автоматически отменяется)
python rest/trading/place_limit_order.py

# Разместить рыночный ордер
python rest/trading/place_market_order.py

# Обновить плечо
python rest/trading/update_leverage.py

# Отменить ордер
python rest/trading/cancel_order.py ETH 12345
```

### WebSocket

Подписки на каналы реального времени:

```bash
# Подписаться на сделки
python websocket/trades.py

# Подписаться на книгу ордеров
python websocket/l2_book.py

# Подписаться на свечи
python websocket/candle.py

# Подписаться на исполнения пользователя
python websocket/user_fills.py
```

## Особенности

### Автономность скриптов
Каждый скрипт полностью автономен и включает:
- Все необходимые импорты
- Загрузку конфигурации
- Обработку ошибок
- Сохранение ответов в JSON
- Вывод результатов в консоль

### Тестирование
Все скрипты протестированы на mainnet с реальными данными:
- Market data скрипты возвращают актуальные рыночные данные
- User data скрипты работают с реальным аккаунтом
- Trading скрипты используют минимальные объёмы
- WebSocket скрипты корректно подключаются и получают данные

### Сохранение ответов
Все ответы API автоматически сохраняются в директории `responses/` с правильным форматированием (indent=2).

## API Documentation

Официальная документация: https://hyperliquid.gitbook.io/hyperliquid-docs/

## Примечания

- Для торговых операций используются минимальные объёмы
- Лимитные ордера размещаются вне спреда и автоматически отменяются
- WebSocket подключения автоматически закрываются после указанного таймаута
- Все приватные запросы используют правильную подпись через hyperliquid-python-sdk

## Безопасность

- Никогда не коммитьте config.json с реальными ключами
- Используйте переменные окружения для production
- Проверяйте все торговые параметры перед исполнением
