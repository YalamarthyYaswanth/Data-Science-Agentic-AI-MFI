# MFI Behavioural Scorecard

This project is the data-validation foundation for a microfinance behavioural
scorecard. Raw borrower data is not included in the repository. Place authorized
CSV extracts in `data/raw/`; do not commit borrower or other sensitive data.

## Setup

From the repository root:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
cd projects/01_MFI_Behavioural_Scorecard
```

On Windows, activate the environment with
`.venv\Scripts\activate` instead.

## Expected raw files

| File | Required columns |
| --- | --- |
| `loan_data.csv` | `Customer_ID`, `Loan_ID`, `Loan_Cycle`, `Loan_Amount`, `Disbursement_Date`, `Loan_Status` |
| `instalment_data.csv` | `Loan_ID`, `Instalment_ID`, `Due_Date`, `Instalment_Amount` |
| `payment_data.csv` | `Loan_ID`, `Payment_ID`, `Payment_Date`, `Payment_Amount`, `Payment_Status` |
| `bureau_data.csv` | `Customer_ID`, `Bureau_Date`, `Active_Lender_Count`, `Total_Obligation`, `Total_Outstanding`, `Max_DPD` |

Column names are trimmed and spaces/hyphens become underscores before
validation. Expected numeric and datetime fields are parsed; invalid non-empty
values and missing required columns are reported as errors. Empty values are
preserved and summarized, not automatically imputed.

## Run the data check

```bash
python run_data_check.py
```

To check a different directory:

```bash
python run_data_check.py --data-dir /path/to/raw/csvs
```

The command reports a summary for each valid dataset, continues checking the
remaining files after an error, and exits non-zero if any file is absent,
unreadable, or fails schema validation.

## Tests

```bash
python -m pytest
```

## Project status and next steps

The current deliverable loads and validates the four documented raw datasets.
Feature engineering, target construction, model training, validation, and
deployment are not implemented yet. In particular, the `BAD_30DPD` target
requires an agreed observation/performance window and verified installment-to-
payment matching rules; those cannot be safely inferred from the current input
schemas alone. Confirm those rules and provide approved data before modelling.
