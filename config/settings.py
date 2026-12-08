
import os
from pathlib import Path
from dotenv import load_dotenv

PROJECT_ROOT = Path(__file__).resolve().parent.parent

load_dotenv(PROJECT_ROOT / ".env")

PROJECT_NAME = os.getenv("PROJECT_NAME", "EchoChain")
ENVIRONMENT = os.getenv("ENVIRONMENT", "development")
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")

DATA_DIR = PROJECT_ROOT / "data"
RAW_DIR = DATA_DIR / "raw"
BRONZE_DIR = DATA_DIR / "bronze"
SILVER_DIR = DATA_DIR / "silver"
GOLD_DIR = DATA_DIR / "gold"

MODEL_DIR = PROJECT_ROOT / "models"
OUTPUT_DIR = PROJECT_ROOT / "outputs"
REPORT_DIR = PROJECT_ROOT / "reports"
LOG_DIR = PROJECT_ROOT / "logs"

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    f"sqlite:///{DATA_DIR / 'echochain.db'}"
)

RANDOM_STATE = int(os.getenv("RANDOM_STATE", 42))
TEST_SIZE = float(os.getenv("TEST_SIZE", 0.20))

EXPECTED_RAW_FILES = [
    "products_raw.csv",
    "bill_of_materials_raw.csv",
    "warranty_claims_raw.csv",
    "secondary_market_listings_raw.csv",
    "sales_volume_raw.csv",
    "refurbishment_costs_raw.csv",
]


def create_project_directories():
    directories = [
        BRONZE_DIR,
        SILVER_DIR,
        GOLD_DIR,
        MODEL_DIR,
        OUTPUT_DIR,
        REPORT_DIR,
        LOG_DIR,
        OUTPUT_DIR / "figures",
        OUTPUT_DIR / "predictions",
        OUTPUT_DIR / "final_results",
    ]

    for directory in directories:
        directory.mkdir(parents=True, exist_ok=True)
