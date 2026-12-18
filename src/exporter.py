from pathlib import Path

from loader import load_csv
from cleaner import clean_data
from logger import get_logger

logger = get_logger()


def export_csv(dataframe, output_path):

    output_path = Path(output_path)

    # Validate file extension
    if output_path.suffix.lower() != ".csv":
        raise ValueError("Output file must have a CSV extension.")

    # Create output directory if it doesn't exist
    output_path.parent.mkdir(parents=True, exist_ok=True)
    logger.info("Exporting cleaned dataset.")

    # Export DataFrame
    dataframe.to_csv(
        output_path,
        index=False,
        encoding="utf-8"
    )

    print(f"Cleaned dataset exported successfully: {output_path}")
    logger.info("Cleaned dataset exported successfully: %s", output_path)


if __name__ == "__main__":

    # Find project directory
    project_root = Path(__file__).resolve().parent.parent

    # Input file
    input_file = project_root / "data" / "input" / "messy_data.csv"

    # Output file
    output_file = project_root / "data" / "output" / "cleaned_data.csv"

    # Load original dataset
    data = load_csv(input_file)

    # Clean dataset
    cleaned_data, summary = clean_data(
        data,
        remove_duplicates=True,
        missing_strategy="fill",
        standardize_city=True
    )

    # Export cleaned dataset
    export_csv(cleaned_data, output_file)

    print("\nCleaning Summary:")

    for key, value in summary.items():
        print(f"{key}: {value}")