from pathlib import Path
from logger import get_logger
import pandas as pd
logger = get_logger()



def load_csv(file_path):

    file_path = Path(file_path)

    logger.info("Loading CSV file: %s", file_path)

    if not file_path.exists():
        logger.error("File not found: %s", file_path)
        raise FileNotFoundError(f"File not found: {file_path}")

    if file_path.suffix.lower() != ".csv":
        raise ValueError("Please provide a CSV file.")

    # Read the CSV file first
    dataframe = pd.read_csv(file_path)

    # Log information after loading
    logger.info(
        "Dataset loaded successfully. Rows: %d, Columns: %d",
        len(dataframe),
        len(dataframe.columns)
    )

    return dataframe


if __name__ == "__main__":

    project_root = Path(__file__).resolve().parent.parent

    input_file = project_root / "data" / "input" / "messy_data.csv"

    data = load_csv(input_file)

    print("Dataset loaded successfully!")
    print(data.head())

    print("\nDataset dimensions:")
    print(data.shape)