
import logging
import os


def setup_logging():
    os.makedirs("logs", exist_ok=True)

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
        handlers=[
            logging.FileHandler("logs/ecochain.log"),
            logging.StreamHandler()
        ],
        force=True
    )

    return logging.getLogger("ECO-Chain")
