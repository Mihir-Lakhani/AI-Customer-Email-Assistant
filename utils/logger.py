import logging
from pathlib import Path


def configure_logging():


    log_file = Path(__file__).resolve().parent / "app.log"

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
        filename=log_file,
        filemode='a'
    )


def get_logger(name: str):
    return logging.getLogger(name)