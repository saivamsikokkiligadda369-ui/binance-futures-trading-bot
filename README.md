# Binance Futures Testnet Trading Bot

A professional Python CLI application for placing orders on Binance USDT-M Futures Testnet.
Built to satisfy the Python Developer Assessment requirements with clean architecture, reusable code, logging, validation, and error handling.

---

# Objective

This project allows users to place futures orders on Binance Testnet using a command-line interface.

Supported order capabilities:

* MARKET orders
* LIMIT orders
* BUY / SELL sides
* Binance Futures Testnet (USDT-M)

---

# Tech Stack

* Python 3.x
* Typer (CLI)
* Rich (terminal UI)
* python-binance SDK
* Tenacity (retry handling)
* python-dotenv (.env config)
* Pytest (tests)

---

# Project Structure

```text
trading_bot_elite_final/
│── bot/
│   │── __init__.py
│   │── client.py           # Binance API wrapper
│   │── logging_config.py  # Logging setup
│   │── orders.py          # Order payload builder
│   │── validators.py      # Input validation
│   │── tests/
│       └── test_validators.py
│
│── bot/logs/              # Log files generated here
│── cli.py                 # CLI entry point
│── requirements.txt
│── .env.example
│── README.md
```

---

# Features

## Core Requirements Implemented

✅ Place MARKET orders
✅ Place LIMIT orders
✅ BUY and SELL supported
✅ CLI user input
✅ Validation of inputs
✅ Structured codebase
✅ Logging to file
✅ Error handling
✅ Clear output summaries
✅ Binance Futures Testnet support

## Bonus Features Added

✅ STOP_MARKET order support
✅ Rich formatted tables
✅ Retry logic for transient API failures
✅ Unit tests
✅ Docker support

---

# Setup Instructions

## 1. Clone or Extract Project

```bash
git clone <your-repository-url>
cd trading_bot
```

Or extract ZIP file and open the folder.

---

## 2. Create Virtual Environment

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### Linux / macOS

```bash
python3 -m venv venv
source venv/bin/activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Binance Futures Testnet Setup

## 1. Create Testnet Account

Open Binance Futures Testnet:

https://testnet.binancefuture.com

Create/login to your account.

## 2. Generate API Keys

Create API credentials.

You will receive:

* API Key
* Secret Key

## 3. Create `.env` File

Create a file named:

```text
.env
```

Paste:

```env
BINANCE_API_KEY=your_testnet_api_key
BINANCE_API_SECRET=your_testnet_secret_key
```

---

# How to Run

# MARKET BUY Order

```bash
python cli.py order --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

# MARKET SELL Order

```bash
python cli.py order --symbol BTCUSDT --side SELL --type MARKET --quantity 0.001
```

# LIMIT BUY Order

```bash
python cli.py order --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.001 --price 50000
```

# LIMIT SELL Order

```bash
python cli.py order --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 100000
```

# STOP MARKET Order (Bonus)

```bash
python cli.py order --symbol BTCUSDT --side SELL --type STOP_MARKET --quantity 0.001 --stop-price 60000
```

---

# Example Output

```text
┌─────────────── Order Request ───────────────┐
│ symbol      BTCUSDT                         │
│ side        BUY                             │
│ type        MARKET                          │
│ quantity    0.001                           │
└─────────────────────────────────────────────┘

┌────────────── Order Response ───────────────┐
│ orderId      123456789                      │
│ status       FILLED                         │
│ executedQty  0.001                          │
│ avgPrice     65200.50                       │
└─────────────────────────────────────────────┘

SUCCESS: Order placed
```

---

# Logging

All requests, responses, and errors are written to:

```text
bot/logs/app.log
```

Example:

```text
2026-04-22 10:00:00 | INFO | REQUEST {...}
2026-04-22 10:00:01 | INFO | RESPONSE {...}
```

---

# Validation Rules

The application validates:

* side must be BUY or SELL
* type must be MARKET / LIMIT / STOP_MARKET
* quantity must be greater than zero
* LIMIT orders require price
* STOP_MARKET requires stop-price
* symbol format checked

---

# Error Handling

Handled scenarios:

* Invalid user input
* Missing API keys
* Network failures
* Binance API errors
* Incorrect order parameters

---

# Run Tests

```bash
pytest
```

---

# Docker Run (Optional)

Build:

```bash
docker build -t trading-bot .
```

Run:

```bash
docker run trading-bot
```

---

# Assumptions

* User already has Binance Futures Testnet account.
* API keys are valid.
* Internet connection available.
* Symbol exists on Binance Futures Testnet.
* Testnet account has virtual balance.

---

# Why This Project Is Production Ready

* Modular architecture
* Reusable functions
* Separation of concerns
* Logging and monitoring support
* Easy to extend for new order types
* Easy deployment with Docker

---

# Future Improvements

* WebSocket live prices
* Position management
* TP/SL automation
* Grid bot
* TWAP execution
* Web dashboard

---

# Author

Kokkiligadda Sai Vamsi


