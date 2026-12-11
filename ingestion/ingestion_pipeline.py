
from config.settings import settings
from ingestion.data_ingestion import DataIngestion
from ingestion.file_validator import FileValidator
from config.logging_config import setup_logging


class IngestionPipeline:

    def __init__(self):
        self.logger = setup_logging()

        self.validator = FileValidator(
            settings.RAW_DATA
        )

        self.ingestion = DataIngestion(
            settings.RAW_DATA
        )

    def run(self):
        self.logger.info("Starting ECO-Chain ingestion")

        validation_result = self.validator.validate_all()

        if not validation_result:
            raise RuntimeError(
                "Dataset validation failed. "
                "Check the raw data directory."
            )

        datasets = self.ingestion.load_all_datasets()

        self.logger.info(
            "All datasets loaded successfully"
        )

        return datasets
