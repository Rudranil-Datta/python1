from binance.client import Client
import os
from dotenv import load_dotenv
import logging


def get_client():
    try:
        # Load environment variables
        load_dotenv()

        api_key = os.getenv("API_KEY")
        api_secret = os.getenv("API_SECRET")

        if not api_key or not api_secret:
            raise ValueError("API_KEY or API_SECRET not found in environment variables")

        # Initialize client
        client = Client(api_key, api_secret)
        

        # Force Futures Testnet URL
        client.FUTURES_URL = "https://testnet.binancefuture.com"

        # Optional: test connection (helps catch auth issues early)
        try:
            client.futures_account_balance()
            logging.info("Connected to Binance Futures Testnet successfully")
        except Exception as e:
            logging.error(f"Connection test failed: {e}")
            raise e

        return client

    except Exception as e:
        logging.error(f"Client initialization failed: {e}")
        raise e