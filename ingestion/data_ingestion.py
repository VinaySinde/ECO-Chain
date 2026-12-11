
import pandas as pd
from pathlib import Path


class DataIngestion:

    def __init__(self, raw_directory):
        self.raw_directory = Path(raw_directory)

    def load_csv(self, filename):
        file_path = self.raw_directory / filename

        if not file_path.exists():
            raise FileNotFoundError(
                f"Dataset not found: {file_path}"
            )

        return pd.read_csv(file_path)

    def load_all_datasets(self):
        datasets = {
            "products": "products_raw.csv",
            "bom": "bom_raw.csv",
            "warranty_claims": "warranty_claims_raw.csv",
            "secondary_listings": "secondary_listings_raw.csv",
            "sales_volume": "sales_volume_raw.csv",
            "refurbishment_costs": "refurbishment_costs_raw.csv"
        }

        loaded_data = {}

        for name, filename in datasets.items():
            loaded_data[name] = self.load_csv(filename)

            print(
                f"[LOADED] {filename} "
                f"| Rows: {len(loaded_data[name])}"
            )

        return loaded_data
