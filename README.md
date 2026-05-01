# Binance Futures Testnet Trading Bot

## 📌 Overview

This project is a Python-based CLI trading bot that places orders on **Binance Futures Testnet (USDT-M)**.

It supports:

* MARKET orders
* LIMIT orders
* STOP-LIMIT orders *(bonus feature)*

The application is designed with clean structure, proper logging, validation, and error handling.

---

## ⚙️ Setup Instructions

### 1. Clone the Repository

```bash
git clone <your-repo-link>
cd trading_bot
```

---

### 2. Create Virtual Environment (recommended)

```bash
python3 -m venv venv
source venv/bin/activate   # Mac/Linux
# OR
venv\Scripts\activate      # Windows
```

---

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4. Setup Binance Futures Testnet

1. Go to Binance Futures Testnet
2. Create an account and log in
3. Generate API Key and Secret
4. Enable **Futures Trading** permissions
5. (Optional) Disable IP restrictions

---

### 5. Configure Environment Variables

Create a `.env` file in the project root:

```env
API_KEY=your_testnet_api_key
API_SECRET=your_testnet_api_secret
```

---

## ▶️ How to Run

### 🔹 Market Order

```bash
python3 cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01
```

---

### 🔹 Limit Order

```bash
python3 cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.01 --price 60000
```

---

### 🔹 Stop-Limit Order (Bonus)

```bash
python3 cli.py --symbol BTCUSDT --side BUY --type STOP_LIMIT --quantity 0.01 --price 60000 --stop_price 60500
```

---

## 📤 Output

The CLI prints:

* Order Request Summary
* Order Response Details:

  * orderId
  * status
  * executedQty
  * avgPrice (if available)
* Success / Failure message

---

## 📄 Logging

All API interactions are logged to:

```
bot.log
```

Logs include:

* Order requests
* Order responses
* Errors and exceptions

---

## 🧱 Project Structure

```
trading_bot/
│
├── bot/
│   ├── client.py          # Binance client setup
│   ├── orders.py          # Order execution logic
│   ├── validators.py      # Input validation
│   ├── logging_config.py  # Logging configuration
│
├── cli.py                 # CLI entry point
├── .env                   # API credentials
├── requirements.txt
├── README.md
├── bot.log                # Generated logs
```

---

## ⚠️ Assumptions

* Only **Binance Futures Testnet (USDT-M)** is used
* Valid trading pairs like `BTCUSDT`, `ETHUSDT` are used
* Quantity respects Binance minimum limits (e.g., `0.01`)
* API keys are valid and have Futures permissions enabled
* Internet connection is stable

---

## 🚨 Error Handling

The application handles:

* Invalid CLI inputs
* API errors (invalid keys, insufficient balance, etc.)
* Network failures

Errors are:

* Displayed in CLI
* Logged in `bot.log`

---

## ⭐ Bonus Feature

### Stop-Limit Order Support

A third order type has been implemented:

* Trigger price (`stop_price`) activates the order
* Limit price (`price`) defines execution level

This extends functionality beyond basic requirements.

---

## ✅ Requirements Covered

* Market and Limit order placement
* CLI input handling
* Structured code (API layer + CLI layer)
* Logging of API requests and responses
* Exception handling
* Testnet usage

---

## 📌 Example Log Output

```
INFO | Placing MARKET order | BTCUSDT | BUY | qty=0.01
INFO | MARKET order response: {...}

INFO | Placing LIMIT order | BTCUSDT | SELL | qty=0.01 | price=60000
INFO | LIMIT order response: {...}
```

---

## 🚀 Notes

* Ensure usage of **Binance Futures Testnet**, not mainnet
* Do not expose API keys publicly
* Use realistic quantities and prices for testing

---

## 👨‍💻 Author

Rudranil Datta
