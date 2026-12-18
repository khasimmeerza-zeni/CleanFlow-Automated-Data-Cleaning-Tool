from pathlib import Path
from loader import load_csv


def profile_data(dataframe):

    # 1. Get dataset dimensions
    total_rows, total_columns = dataframe.shape

    # 2. Count missing values in each column
    missing_values = dataframe.isnull().sum()

    # 3. Calculate missing value percentage
    if total_rows > 0:
        missing_percentage = (
            missing_values / total_rows * 100
        ).round(2)
    else:
        missing_percentage = missing_values.astype(float)

    # 4. Count exact duplicate rows
    duplicate_rows = dataframe.duplicated().sum()

    # 5. Collect information about each column
    column_information = {}

    for column in dataframe.columns:

        column_information[column] = {

            "data_type": str(dataframe[column].dtype),

            "missing_values": int(missing_values[column]),

            "missing_percentage": float(
                missing_percentage[column]
            ),

            "unique_values": int(
                dataframe[column].nunique()
            )
        }

    # 6. Generate the complete profile
    report = {

        "total_rows": int(total_rows),

        "total_columns": int(total_columns),

        "total_missing_values": int(missing_values.sum()),

        "duplicate_rows": int(duplicate_rows),

        "columns": column_information
    }

    return report


if __name__ == "__main__":

    # Find project directory
    project_root = Path(__file__).resolve().parent.parent

    # Locate input CSV
    input_file = project_root / "data" / "input" / "messy_data.csv"

    # Load dataset
    data = load_csv(input_file)

    # Generate profile
    result = profile_data(data)

    # Display report
    print("\n========== DATA QUALITY REPORT ==========")

    print("Total Rows:", result["total_rows"])

    print("Total Columns:", result["total_columns"])

    print("Total Missing Values:", result["total_missing_values"])

    print("Duplicate Rows:", result["duplicate_rows"])

    print("\n---------- COLUMN INFORMATION ----------")

    for column, details in result["columns"].items():

        print("\nColumn:", column)

        print("Data Type:", details["data_type"])

        print("Missing Values:", details["missing_values"])

        print("Missing Percentage:", details["missing_percentage"], "%")

        print("Unique Values:", details["unique_values"])