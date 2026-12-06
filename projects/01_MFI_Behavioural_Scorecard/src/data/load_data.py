import pandas as pd
from pathlib import Path


def load_csv(file_path):
    file_path = Path(file_path)
    if not file_path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")
    return pd.read_csv(file_path)

def standardize_columns(df):
    df = df.copy()
    df.columns = [
        str(column).strip().replace(" ", "_").replace("-", "_")
        for column in df.columns
    ]
    if df.columns.has_duplicates:
        duplicates = df.columns[df.columns.duplicated()].unique().tolist()
        raise ValueError(f"Duplicate columns after standardization: {duplicates}")
    return df


def validate_required_columns(df, required_columns):
    missing_columns = [column for column in required_columns if column not in df.columns]
    if missing_columns:
        raise ValueError(f"Missing required columns: {missing_columns}")
    return True


def validate_schema(df, schema):
    validate_required_columns(df, schema)
    validated = df.copy()
    errors = []

    for column, data_type in schema.items():
        original = validated[column]
        if data_type == "string":
            validated[column] = original.astype("string")
        elif data_type == "numeric":
            converted = pd.to_numeric(original, errors="coerce")
            invalid = original.notna() & converted.isna()
            if invalid.any():
                errors.append(f"{column}: invalid numeric values at rows {invalid[invalid].index.tolist()[:5]}")
            else:
                validated[column] = converted
        elif data_type == "datetime":
            converted = pd.to_datetime(original, errors="coerce")
            invalid = original.notna() & converted.isna()
            if invalid.any():
                errors.append(f"{column}: invalid datetime values at rows {invalid[invalid].index.tolist()[:5]}")
            else:
                validated[column] = converted
        else:
            raise ValueError(f"Unsupported schema type {data_type!r} for column {column!r}")

    if errors:
        raise ValueError("Schema validation failed: " + "; ".join(errors))
    return validated

def data_summary(df):
    summary = pd.DataFrame({
        "Column": df.columns,
        "Data_Type": df.dtypes.astype(str).values,
        "Missing_Count": df.isna().sum().values,
        "Missing_Percentage": df.isna().mean().values * 100,
        "Unique_Count": df.nunique().values
    })
    return summary