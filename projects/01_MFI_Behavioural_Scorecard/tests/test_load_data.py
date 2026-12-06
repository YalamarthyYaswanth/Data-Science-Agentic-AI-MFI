import pandas as pd
import pytest

from src.data.load_data import (
    load_csv,
    standardize_columns,
    validate_required_columns,
    validate_schema,
)


def test_load_csv_reports_missing_file(tmp_path):
    with pytest.raises(FileNotFoundError, match="File not found"):
        load_csv(tmp_path / "missing.csv")


def test_standardize_columns_rejects_normalization_collisions():
    df = pd.DataFrame([[1, 2]], columns=["Loan ID", "Loan-ID"])

    with pytest.raises(ValueError, match="Duplicate columns"):
        standardize_columns(df)


def test_validate_schema_converts_expected_types_and_preserves_missing():
    df = pd.DataFrame({
        "Customer_ID": [123, None],
        "Loan_Amount": ["125.50", None],
        "Disbursement_Date": ["2025-01-02", None],
    })
    expected = {
        "Customer_ID": "string",
        "Loan_Amount": "numeric",
        "Disbursement_Date": "datetime",
    }

    result = validate_schema(df, expected)

    assert str(result["Customer_ID"].dtype) == "string"
    assert pd.api.types.is_numeric_dtype(result["Loan_Amount"])
    assert pd.api.types.is_datetime64_any_dtype(result["Disbursement_Date"])
    assert result.isna().sum().to_dict() == {
        "Customer_ID": 1,
        "Loan_Amount": 1,
        "Disbursement_Date": 1,
    }


def test_validate_schema_reports_missing_and_invalid_fields():
    df = pd.DataFrame({
        "Loan_Amount": ["not-a-number"],
        "Disbursement_Date": ["not-a-date"],
    })

    with pytest.raises(ValueError, match="Missing required columns"):
        validate_required_columns(df, ["Loan_ID"])

    with pytest.raises(ValueError) as error:
        validate_schema(df, {
            "Loan_Amount": "numeric",
            "Disbursement_Date": "datetime",
        })

    assert "Loan_Amount: invalid numeric values" in str(error.value)
    assert "Disbursement_Date: invalid datetime values" in str(error.value)
