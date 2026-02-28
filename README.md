# Binance Futures Testnet Trading Bot

## Setup

1. Create virtual environment
   python -m venv venv

2. Activate environment (Windows)
   venv\Scripts\activate

3. Install requirements
   pip install -r requirements.txt

4. Add API keys in .env file

---

## Run MARKET Order

python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

---

## Run LIMIT Order

python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 70000

---

## Very Important

README is just instructions for how to use this project.
It is not something you run.