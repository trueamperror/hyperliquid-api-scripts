# Hyperliquid API Python Scripts

![Python](https://img.shields.io/badge/python-3.9+-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)
![Status](https://img.shields.io/badge/status-production-brightgreen.svg)

Полная библиотека автономных Python-скриптов для работы с Hyperliquid API. Каждый скрипт протестирован на mainnet и содержит реальные примеры ответов от биржи.

## 🌟 Особенности

- ✅ **Полностью автономные скрипты** - каждый работает независимо
- ✅ **Протестировано на mainnet** - все скрипты проверены с реальными данными
- ✅ **Реальные примеры ответов** - каждый запрос сохраняет JSON ответ
- ✅ **Senior-level код** - чистый, без комментариев-воды, с type hints
- ✅ **REST API & WebSocket** - полное покрытие API
- ✅ **Market Data, Trading, User Data** - все категории эндпоинтов

## 📁 Структура проекта

```
.
├── rest/
│   ├── market_data/          # 8 публичных скриптов
│   ├── user_data/            # 8 приватных скриптов  
│   └── trading/              # 5 торговых скриптов
├── websocket/                # 4 WebSocket канала
├── responses/                # Примеры реальных ответов API
├── config.example.json       # Пример конфигурации
└── README.md                 # Эта документация
```

## �� Быстрый старт

### 1. Клонирование репозитория

```bash
git clone https://github.com/YOUR_USERNAME/hyperliquid-api-scripts.git
cd hyperliquid-api-scripts
```

### 2. Установка зависимостей

```bash
pip install requests eth-account eth-abi websockets hyperliquid-python-sdk
```

### 3. Настройка конфигурации

Скопируйте пример конфига и заполните своими данными:

```bash
cp config.example.json config.json
```

Отредактируйте `config.json`:

```json
{
  "secret_key": "0xYOUR_PRIVATE_KEY_HERE",
  "account_address": "0xYOUR_WALLET_ADDRESS_HERE",
  "base_url": "https://api.hyperliquid.xyz",
  "environment": "mainnet"
}
```

⚠️ **ВАЖНО:** Никогда не коммитьте `config.json` с реальными ключами!

### 4. Запуск скриптов

#### Публичные данные (не требуют ключей)

```bash
# Получить метаданные всех активов
python rest/market_data/meta.py

# Получить книгу ордеров для BTC
python rest/market_data/l2_book.py

# Получить все текущие цены
python rest/market_data/all_mids.py
```

#### Приватные данные (требуют config.json)

```bash
# Проверить баланс и позиции
python rest/user_data/clearinghouse_state.py

# Получить открытые ордера
python rest/user_data/frontend_open_orders.py

# История сделок
python rest/user_data/user_fills.py
```

#### Торговля (осторожно - реальные деньги!)

```bash
# Разместить лимитный ордер
python rest/trading/place_limit_order.py

# Обновить плечо для актива
python rest/trading/update_leverage.py
```

#### WebSocket подписки

```bash
# Подписаться на сделки BTC
python websocket/trades.py

# Подписаться на обновления книги ордеров
python websocket/l2_book.py

# Подписаться на свои исполнения
python websocket/user_fills.py
```

## 📚 Документация API

### REST API - Market Data (8 скриптов)

| Скрипт | Описание | Авторизация |
|--------|----------|-------------|
| `meta.py` | Метаданные perpetual futures | ❌ |
| `meta_and_asset_ctxs.py` | Метаданные + контексты активов | ❌ |
| `spot_meta.py` | Метаданные спот рынка | ❌ |
| `spot_meta_and_asset_ctxs.py` | Спот метаданные + контексты | ❌ |
| `all_mids.py` | Текущие средние цены | ❌ |
| `l2_book.py` | Книга ордеров L2 | ❌ |
| `candle_snapshot.py` | Исторические свечи | ❌ |
| `funding_history.py` | История funding rate | ❌ |

### REST API - User Data (8 скриптов)

| Скрипт | Описание | Авторизация |
|--------|----------|-------------|
| `clearinghouse_state.py` | Баланс и позиции | ✅ |
| `spot_clearinghouse_state.py` | Спот балансы | ✅ |
| `frontend_open_orders.py` | Открытые ордера | ✅ |
| `user_fills.py` | Последние исполнения | ✅ |
| `user_fills_by_time.py` | Исполнения за период | ✅ |
| `user_rate_limit.py` | Текущие лимиты API | ✅ |
| `order_status.py` | Статус конкретного ордера | ✅ |
| `historical_orders.py` | История всех ордеров | ✅ |

### REST API - Trading (5 скриптов)

| Скрипт | Описание | Авторизация |
|--------|----------|-------------|
| `place_market_order.py` | Рыночный ордер | ✅ |
| `place_limit_order.py` | Лимитный ордер | ✅ |
| `cancel_order.py` | Отменить по OID | ✅ |
| `cancel_by_cloid.py` | Отменить по Client OID | ✅ |
| `update_leverage.py` | Изменить плечо | ✅ |

### WebSocket Channels (4 скрипта)

| Скрипт | Описание | Авторизация |
|--------|----------|-------------|
| `trades.py` | Поток сделок | ❌ |
| `l2_book.py` | Обновления книги ордеров | ❌ |
| `candle.py` | Обновления свечей | ❌ |
| `user_fills.py` | Личные исполнения | ✅ |

## 💡 Примеры использования

### Получить текущую цену BTC

```python
import sys
sys.path.append('.')
from rest.market_data.all_mids import get_all_mids

mids = get_all_mids()
btc_price = mids.get("BTC")
print(f"BTC Price: ${btc_price}")
```

### Проверить свой баланс

```python
import json
from pathlib import Path
from rest.user_data.clearinghouse_state import get_clearinghouse_state

with open("config.json") as f:
    config = json.load(f)

state = get_clearinghouse_state(config["account_address"])
balance = state["marginSummary"]["accountValue"]
print(f"Account Value: ${balance}")
```

## 🔒 Безопасность

- ✅ Используйте `config.example.json` как шаблон
- ✅ Добавьте `config.json` в `.gitignore` (уже включено)
- ✅ Храните приватные ключи в переменных окружения для production
- ✅ Тестируйте торговые скрипты с минимальными объёмами
- ✅ Всегда проверяйте параметры перед размещением ордеров

## 🧪 Тестирование

Все скрипты протестированы на Hyperliquid mainnet:

- ✅ **Market Data**: получены реальные данные по всем активам
- ✅ **User Data**: проверены на реальном аккаунте
- ✅ **Trading**: размещены и отменены тестовые ордера
- ✅ **WebSocket**: получены live потоки данных
- ✅ Все ответы сохранены в `responses/` для справки

## 📖 Полезные ссылки

- [Hyperliquid Documentation](https://hyperliquid.gitbook.io/hyperliquid-docs/)
- [Hyperliquid Python SDK](https://github.com/hyperliquid-dex/hyperliquid-python-sdk)
- [API Reference](https://hyperliquid.gitbook.io/hyperliquid-docs/for-developers/api)

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

MIT License - см. [LICENSE](LICENSE) для деталей

## ⚠️ Disclaimer

Этот проект предоставляется "как есть". Используйте на свой риск. Авторы не несут ответственности за потерю средств при использовании торговых скриптов. Всегда тестируйте с минимальными объёмами.

---

**Made with ❤️ for Hyperliquid community**
