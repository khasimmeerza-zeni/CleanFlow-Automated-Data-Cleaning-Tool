# CleanFlow – Automated Data Cleaning Tool

CleanFlow is a Python-based automated data cleaning tool designed to identify data quality issues, clean messy CSV datasets, generate data quality reports, and export cleaned datasets.

The project demonstrates fundamental data engineering concepts, including data profiling, data transformation, validation, batch processing, logging, and pipeline orchestration.

## Features

- **CSV Loading:** Load datasets using Pandas.
- **Missing Value Detection:** Identify and count missing values.
- **Duplicate Detection:** Identify and remove exact duplicate rows.
- **Data Type Handling:** Convert invalid numerical values into missing values.
- **Data Cleaning:** Fill, drop, or preserve missing values.
- **Data Standardization:** Standardize city names.
- **Data Quality Reports:** Generate JSON reports before and after cleaning.
- **CSV Export:** Export cleaned datasets separately.
- **Logging:** Record application activities and errors.
- **Batch Processing:** Process multiple CSV files automatically.
- **Command-Line Interface:** Allow users to select input files and cleaning options.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Pandas | Data loading and manipulation |
| NumPy | Numerical data operations |
| JSON | Data quality reports |
| Logging | Application activity tracking |
| Argparse | Command-line arguments |
| Git | Version control |

## Project Architecture

```text
CleanFlow/
│
├── data/
│   ├── input/
│   │   └── messy_data.csv
│   │
│   └── output/
│
├── src/
│   ├── main.py
│   ├── loader.py
│   ├── profiler.py
│   ├── cleaner.py
│   ├── reporter.py
│   ├── exporter.py
│   └── logger.py
│
├── reports/
├── logs/
│
├── requirements.txt
├── README.md
└── .gitignore
```

## How It Works

CleanFlow follows a data processing pipeline:

```text
       Raw CSV Dataset
              |
              v
          CSV Loader
              |
              v
         Data Profiler
              |
              v
         Data Cleaner
              |
              v
       Quality Validation
              |
              v
         CSV Exporter
              |
              v
       JSON Report Generator
              |
              v
        Logging System
```

## Installation

### 1. Clone or download the repository

Open the project folder in VS Code.

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

## Usage

### 1. Process the default CSV file

```bash
python src/main.py
```

### 2. Process a specific CSV file

```bash
python src/main.py --input data/input/sales.csv
```

### 3. Select a missing value strategy

Fill missing values:

```bash
python src/main.py --missing fill
```

Remove rows containing missing values:

```bash
python src/main.py --missing drop
```

Preserve missing values:

```bash
python src/main.py --missing keep
```

### 4. Keep duplicate rows

```bash
python src/main.py --keep-duplicates
```

### 5. Disable city standardization

```bash
python src/main.py --no-standardize-city
```

### 6. Process multiple CSV files

```bash
python src/main.py --batch
```

### 7. Batch processing with custom options

```bash
python src/main.py --batch --missing drop
```

## Output

CleanFlow generates three types of output.

**1. Cleaned CSV Files**

Location:

```text
data/output/
```

**2. Data Quality Reports**

Location:

```text
reports/
```

Reports contain:
- Total rows and columns.
- Missing values.
- Duplicate rows.
- Column data types.
- Missing value percentages.
- Before-and-after cleaning information.

**3. Application Logs**

Location:

```text
logs/cleaning.log
```

Logs record loading, cleaning, exporting, warnings, and errors.

## Data Cleaning Strategies

| Strategy | Description |
|---|---|
| Fill | Replaces missing numerical values with medians and missing text values with Unknown |
| Drop | Removes rows containing missing values |
| Keep | Preserves missing values |

The current cleaning implementation includes numerical conversion rules for the `age` and `salary` columns and standardization for the `city` column.

Additional dataset-specific validation rules can be added to support other data schemas.

## Future Enhancements

- MySQL database integration.
- Advanced data validation rules.
- Interactive Streamlit dashboard.
- Automated scheduled data processing.
- Improved support for different dataset schemas.
- Enhanced data quality metrics.

## Learning Outcomes

Through this project, I explored:

- Python modular programming.
- Pandas DataFrame operations.
- Data profiling and cleaning.
- Missing value and duplicate handling.
- JSON report generation.
- Python logging.
- Command-line interfaces.
- Batch processing.
- Data pipeline orchestration.

## Author

Developed as a hands-on project to explore Python-based data engineering and data quality management.