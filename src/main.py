import argparse
from pathlib import Path

from loader import load_csv
from profiler import profile_data
from cleaner import clean_data
from exporter import export_csv
from reporter import save_report
from logger import get_logger


# Initialize logger
logger = get_logger()


# ==========================================
# 1. COMMAND LINE ARGUMENTS
# ==========================================

def parse_arguments():

    parser = argparse.ArgumentParser(
        description="CleanFlow - Automated Data Cleaning Tool"
    )

    # Input CSV file
    parser.add_argument(
        "--input",
        type=Path,
        default=Path("data/input/messy_data.csv"),
        help="Path to the input CSV file"
    )

    # Missing value strategy
    parser.add_argument(
        "--missing",
        choices=["fill", "drop", "keep"],
        default="fill",
        help="Choose how to handle missing values"
    )

    # Duplicate removal option
    parser.add_argument(
        "--keep-duplicates",
        action="store_false",
        dest="remove_duplicates",
        help="Keep duplicate rows"
    )

    # City standardization option
    parser.add_argument(
        "--no-standardize-city",
        action="store_false",
        dest="standardize_city",
        help="Do not standardize city names"
    )

    # Batch processing option
    parser.add_argument(
        "--batch",
        action="store_true",
        help="Process all CSV files in the input directory"
    )

    # Default settings
    parser.set_defaults(
        remove_duplicates=True,
        standardize_city=True
    )

    return parser.parse_args()


# ==========================================
# 2. SINGLE CSV PIPELINE
# ==========================================

def run_pipeline(
    input_file,
    output_file,
    report_file,
    remove_duplicates=True,
    missing_strategy="fill",
    standardize_city=True
):

    try:

        logger.info("========== CleanFlow Pipeline Started ==========")

        print("\nOriginal Dataset Loaded Successfully!")

        # STEP 1: Load original dataset

        logger.info("Loading original dataset.")

        data = load_csv(input_file)

        # STEP 2: Analyze original dataset

        print("\nAnalyzing Original Dataset...")

        before_report = profile_data(data)

        # STEP 3: Clean dataset

        print("\nCleaning Dataset...")

        logger.info(
            "Selected missing strategy: %s",
            missing_strategy
        )

        cleaned_data, cleaning_summary = clean_data(
            data,
            remove_duplicates=remove_duplicates,
            missing_strategy=missing_strategy,
            standardize_city=standardize_city
        )

        # STEP 4: Analyze cleaned dataset

        print("\nAnalyzing Cleaned Dataset...")

        after_report = profile_data(cleaned_data)

        # STEP 5: Export cleaned dataset

        print("\nExporting Cleaned Dataset...")

        export_csv(cleaned_data, output_file)

        # STEP 6: Generate complete quality report

        complete_report = {

            "before_cleaning": before_report,

            "cleaning_summary": cleaning_summary,

            "after_cleaning": after_report

        }

        save_report(complete_report, report_file)

        # STEP 7: Display final summary

        print("\n========== FINAL CLEANING SUMMARY ==========")

        for key, value in cleaning_summary.items():

            print(f"{key}: {value}")

        logger.info("CleanFlow Pipeline Completed Successfully.")

        print("\nCleanFlow Pipeline Executed Successfully!")

        return True

    except Exception:

        logger.exception("CleanFlow Pipeline Failed.")

        print(
            "\nPipeline execution failed. "
            "Check cleaning.log for details."
        )

        raise


# ==========================================
# 3. BATCH PROCESSING
# ==========================================

def run_batch(
    input_directory,
    project_root,
    remove_duplicates=True,
    missing_strategy="fill",
    standardize_city=True
):

    logger.info("========== Batch Processing Started ==========")

    input_directory = Path(input_directory)

    # Find all CSV files
    csv_files = sorted(
        [
            file for file in input_directory.iterdir()
            if file.is_file() and file.suffix.lower() == ".csv"
        ]
    ) if input_directory.exists() else []

    # Check whether CSV files exist
    if not csv_files:

        print("\nNo CSV files found in the input directory.")

        logger.warning("No CSV files found.")

        return

    total_files = len(csv_files)

    successful_files = 0
    failed_files = 0

    print(f"\nFound {total_files} CSV files.")

    # Process every CSV file
    for input_file in csv_files:

        print("\n" + "=" * 50)

        print(f"Processing: {input_file.name}")

        # Generate output filenames
        output_file = (
            project_root
            / "data"
            / "output"
            / f"{input_file.stem}_cleaned.csv"
        )

        report_file = (
            project_root
            / "reports"
            / f"{input_file.stem}_quality_report.json"
        )

        try:

            run_pipeline(
                input_file,
                output_file,
                report_file,
                remove_duplicates=remove_duplicates,
                missing_strategy=missing_strategy,
                standardize_city=standardize_city
            )

            successful_files += 1

        except Exception:

            failed_files += 1

            logger.error(
                "Failed to process file: %s",
                input_file.name
            )

            print(f"Failed to process: {input_file.name}")

    # Final batch summary
    print("\n" + "=" * 50)

    print("========== BATCH PROCESSING SUMMARY ==========")

    print("Total files:", total_files)

    print("Successful files:", successful_files)

    print("Failed files:", failed_files)

    logger.info(
        "Batch processing completed. "
        "Total: %d, Successful: %d, Failed: %d",
        total_files,
        successful_files,
        failed_files
    )

    print("\nBatch Processing Completed!")


# ==========================================
# 4. MAIN EXECUTION
# ==========================================

if __name__ == "__main__":

    # Find project root directory
    project_root = Path(__file__).resolve().parent.parent

    # Read terminal arguments
    args = parse_arguments()

    # ======================================
    # BATCH PROCESSING MODE
    # ======================================

    if args.batch:

        input_directory = project_root / "data" / "input"

        run_batch(
            input_directory,
            project_root,
            remove_duplicates=args.remove_duplicates,
            missing_strategy=args.missing,
            standardize_city=args.standardize_city
        )

    # ======================================
    # SINGLE FILE PROCESSING MODE
    # ======================================

    else:

        # Get input file path
        input_file = args.input

        if not input_file.is_absolute():

            input_file = project_root / input_file

        input_file = input_file.resolve()

        # Generate output file path
        output_file = (
            project_root
            / "data"
            / "output"
            / f"{input_file.stem}_cleaned.csv"
        )

        # Generate report path
        report_file = (
            project_root
            / "reports"
            / f"{input_file.stem}_quality_report.json"
        )

        # Execute pipeline
        run_pipeline(
            input_file,
            output_file,
            report_file,
            remove_duplicates=args.remove_duplicates,
            missing_strategy=args.missing,
            standardize_city=args.standardize_city
        )