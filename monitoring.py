import logging
from pathlib import Path

PROJECT_FOLDER = Path(__file__).resolve().parent
LOG_FILE = PROJECT_FOLDER / "pipeline.log"

logging.basicConfig(
    filename=str(LOG_FILE),
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    force=True
)

def log_schema_change(message):
    logging.warning("SCHEMA CHANGE: " + message)
    print("Monitoring Alert:", message)

def log_data_error(message):
    logging.error("DATA QUALITY ERROR: " + message)
    print("Data Quality Alert:", message)

def log_success(message):
    logging.info(message)
