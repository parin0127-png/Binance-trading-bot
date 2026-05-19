from dotenv import load_dotenv
from binance.client import Client
from bot.logging_config import setup_logger
import os


def get_client():
    load_dotenv()
    logger = setup_logger("client")

    try : 
        api_key = os.getenv("BINANCE_API_KEY")
        api_secret = os.getenv("SECRET_KEY")

        logger.info("Initializing Binance testnet client")

        client = Client(api_key = api_key, api_secret = api_secret, testnet = True)

        logger.info("Client initialized successfully")
        return client
    except Exception as e:
        logger.error(f"Failed to initialize client: {e}")
        raise