# Trading Bot — Binance Futures Testnet

A Python CLI application to place Market and Limit orders on Binance Futures Testnet (USDT-M).

## Setup

1. Clone the repository
2. Install dependencies:
   pip install -r requirements.txt

3. Create a .env file in the root folder with:
   BINANCE_API_KEY=your_api_key_here
   SECRET_KEY=your_secret_key_here

## How to Run

Place a MARKET order:
python cli.py --symbol BTCUSDT --side BUY --order-type MARKET --quantity 0.001

Place a LIMIT order:
python cli.py --symbol BTCUSDT --side BUY --order-type LIMIT --quantity 0.001 --price 50000

## Project Structure

trading_bot/
├── bot/
│   ├── __init__.py
│   ├── client.py
│   ├── orders.py
│   ├── validators.py
│   └── logging_config.py
├── logs/
│   └── trading_bot.log
├── cli.py
├── .env
├── requirements.txt
└── README.md

## Logs

All API requests, responses, and errors are logged to logs/trading_bot.log