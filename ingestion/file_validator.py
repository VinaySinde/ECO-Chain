
import pandas as pd
from pathlib import Path


class FileValidator:

    REQUIRED_FILES = [
        "products_raw.csv",
        "bom_raw.csv",
        "warranty_claims_raw.csv",
        "secondary_listings_raw.csv",
        "sales_volume_raw.csv",
        "refurbishment_costs_raw.csv"
    ]

    def __init__(self, raw_directory):
        self.raw_directory = Path(raw_directory)

    def validate_files(self):
        results = {}

        for filename in self.REQUIRED_FILES:
            file_path = self.raw_directory / filename
            results[filename] = file_path.exists()

        return results

    def validate_csv(self, file_path):
        try:
            df = pd.read_csv(file_path)

            if df.empty:
                return False

            return True

        except Exception:
            return False

    def validate_all(self):
        results = self.validate_files()

        for filename, exists in results.items():
            if not exists:
                print(f"[MISSING] {filename}")
                continue

            valid = self.validate_csv(
                self.raw_directory / filename
            )

            print(
                f"[OK] {filename}"
                if valid
                else f"[INVALID] {filename}"
            )

        return all(results.values())
