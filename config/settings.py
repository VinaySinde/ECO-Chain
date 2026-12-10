
import os
import yaml
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent.parent


def load_config():
    config_path = BASE_DIR / "config" / "config.yaml"

    with open(config_path, "r", encoding="utf-8") as file:
        return yaml.safe_load(file)


class Settings:
    def __init__(self):
        self.config = load_config()

        self.PROJECT_NAME = os.getenv(
            "PROJECT_NAME",
            self.config["project"]["name"]
        )

        self.ENVIRONMENT = os.getenv(
            "ENVIRONMENT",
            "development"
        )

        self.RAW_DATA = BASE_DIR / self.config["paths"]["raw"]
        self.PROCESSED_DATA = BASE_DIR / self.config["paths"]["processed"]
        self.CURATED_DATA = BASE_DIR / self.config["paths"]["curated"]
        self.OUTPUTS = BASE_DIR / self.config["paths"]["outputs"]
        self.REPORTS = BASE_DIR / self.config["paths"]["reports"]
        self.LOGS = BASE_DIR / self.config["paths"]["logs"]

        self.DATABASE_URL = os.getenv(
            "DATABASE_URL",
            "sqlite:///ecochain.db"
        )

        self.RANDOM_STATE = self.config["machine_learning"]["random_state"]
        self.TEST_SIZE = self.config["machine_learning"]["test_size"]


settings = Settings()
