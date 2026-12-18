from pathlib import Path
import json

from loader import load_csv
from profiler import profile_data


def save_report(report, output_path):

    output_path = Path(output_path)

    # Create the output directory if it doesn't exist
    output_path.parent.mkdir(parents=True, exist_ok=True)

    # Save report as JSON
    with open(output_path, "w", encoding="utf-8") as file:

        json.dump(report, file, indent=4)

    print("Data quality report generated successfully!")


if __name__ == "__main__":

    # Find project directory
    project_root = Path(__file__).resolve().parent.parent

    # Input dataset
    input_file = project_root / "data" / "input" / "messy_data.csv"

    # Output report
    report_file = project_root / "reports" / "data_quality_report.json"

    # Load dataset
    data = load_csv(input_file)

    # Analyze dataset
    report = profile_data(data)

    # Generate JSON report
    save_report(report, report_file)