import logging
from pathlib import Path


def get_logger():

    # Find project directory
    project_root = Path(__file__).resolve().parent.parent

    # Create logs directory
    log_directory = project_root / "logs"

    log_directory.mkdir(parents=True, exist_ok=True)

    # Log file location
    log_file = log_directory / "cleaning.log"

    # Create logger
    logger = logging.getLogger("CleanFlow")

    logger.setLevel(logging.INFO)

    logger.propagate = False

    # Prevent duplicate handlers
    if not logger.handlers:

        # Create file handler
        file_handler = logging.FileHandler(
            log_file,
            encoding="utf-8"
        )

        # Define log format
        formatter = logging.Formatter(
            "%(asctime)s | %(levelname)s | %(message)s"
        )

        file_handler.setFormatter(formatter)

        # Attach handler to logger
        logger.addHandler(file_handler)

    return logger


if __name__ == "__main__":

    logger = get_logger()

    logger.info("CleanFlow logging system initialized.")

    print("Logging system initialized successfully!")