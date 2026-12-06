import argparse
from pathlib import Path

import pandas as pd

from src.config import schema
from src.config.settings import RAW_DATA_DIR
from src.data.load_data import data_summary, load_csv, standardize_columns, validate_schema


DATASETS = {
    "LOAN": ("loan_data.csv", schema.LOAN_SCHEMA),
    "INSTALMENT": ("instalment_data.csv", schema.INSTALMENT_SCHEMA),
    "PAYMENT": ("payment_data.csv", schema.PAYMENT_SCHEMA),
    "BUREAU": ("bureau_data.csv", schema.BUREAU_SCHEMA),
}


def main(argv=None):
    parser = argparse.ArgumentParser(description="Check raw scorecard CSV files against their expected schemas.")
    parser.add_argument(
        "--data-dir",
        type=Path,
        default=RAW_DATA_DIR,
        help=f"Directory containing the raw CSV files (default: {RAW_DATA_DIR})",
    )
    args = parser.parse_args(argv)
    failures = []

    for name, (filename, expected_schema) in DATASETS.items():
        file_path = args.data_dir / filename
        print(f"\n{'=' * 70}\nDATASET: {name}\n{'=' * 70}")
        try:
            df = standardize_columns(load_csv(file_path))
            df = validate_schema(df, expected_schema)
        except (FileNotFoundError, pd.errors.EmptyDataError, pd.errors.ParserError, ValueError) as error:
            print(f"ERROR: {error}")
            failures.append(name)
            continue

        print(f"Rows: {len(df)}")
        print(f"Duplicate rows: {df.duplicated().sum()}")
        print(f"Columns: {df.columns.tolist()}")
        print("\nData summary:")
        print(data_summary(df).to_string(index=False))

    if failures:
        print(f"\nData check failed for: {', '.join(failures)}")
        return 1

    print("\nAll datasets passed schema validation.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())