import pandas as pd
from pathlib import Path

from loader import load_csv
from logger import get_logger

logger = get_logger()


def clean_data(
    dataframe,
    remove_duplicates=True,
    missing_strategy="fill",
    standardize_city=True
):

    # Create a copy of the original dataset
    cleaned_data = dataframe.copy()
    logger.info("Starting data cleaning.")

    original_rows = len(cleaned_data)

    original_missing = int(
        cleaned_data.isnull().sum().sum()
    )

    # Step 1: Convert incorrect numeric values

    numeric_columns = ["age", "salary"]

    invalid_values = {}

    for column in numeric_columns:

        if column in cleaned_data.columns:

            original_values = cleaned_data[column]

            converted_values = pd.to_numeric(
                original_values,
                errors="coerce"
            )

            invalid_count = (
                original_values.notna() &
                converted_values.isna()
            ).sum()

            invalid_values[column] = int(invalid_count)

            cleaned_data[column] = converted_values
            if invalid_count > 0:
                logger.warning(
                    "%d invalid values found in column %s",
                    invalid_count,
                    column
                    )

    # Step 2: Remove exact duplicate rows

    duplicates_removed = 0

    if remove_duplicates:

        duplicates_removed = int(
            cleaned_data.duplicated().sum()
        )

        cleaned_data = cleaned_data.drop_duplicates()
        logger.info(
    "%d duplicate rows removed.",
    duplicates_removed
)

    # Step 3: Standardize city names

    if standardize_city and "city" in cleaned_data.columns:

        cleaned_data["city"] = (
            cleaned_data["city"]
            .astype("string")
            .str.strip()
            .str.title()
        )

    # Step 4: Handle missing values

    if missing_strategy == "fill":

        for column in cleaned_data.columns:

            if pd.api.types.is_numeric_dtype(
                cleaned_data[column]
            ):

                median_value = cleaned_data[column].median()

                if pd.notna(median_value):

                    cleaned_data[column] = (
                        cleaned_data[column].fillna(median_value)
                    )

            else:

                cleaned_data[column] = (
                    cleaned_data[column].fillna("Unknown")
                )

    elif missing_strategy == "drop":

        cleaned_data = cleaned_data.dropna()

    elif missing_strategy == "keep":

        pass

    else:

        raise ValueError(
            "Invalid missing strategy. Choose fill, drop, or keep."
        )

    # Step 5: Generate cleaning summary

    summary = {

        "original_rows": original_rows,

        "final_rows": len(cleaned_data),

        "rows_removed": original_rows - len(cleaned_data),

        "original_missing_values": original_missing,

        "remaining_missing_values": int(
            cleaned_data.isnull().sum().sum()
        ),

        "duplicates_removed": duplicates_removed,

        "invalid_numeric_values": invalid_values

    }
    logger.info("Data cleaning completed successfully.")

    return cleaned_data, summary


if __name__ == "__main__":

    # Find project directory

    project_root = Path(__file__).resolve().parent.parent

    # Input file

    input_file = (
        project_root / "data" / "input" / "messy_data.csv"
    )

    # Load dataset

    data = load_csv(input_file)

    # Choose cleaning options

    cleaned_data, summary = clean_data(
        data,
        remove_duplicates=True,
        missing_strategy="fill",
        standardize_city=True
    )

    # Display cleaned dataset

    print("\n========== CLEANED DATASET ==========")

    print(cleaned_data.to_string(index=False))

    # Display cleaning summary

    print("\n========== CLEANING SUMMARY ==========")

    for key, value in summary.items():

        print(f"{key}: {value}")