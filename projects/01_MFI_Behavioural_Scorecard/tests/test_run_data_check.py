import pandas as pd

from src.run_data_check import DATASETS, main


def test_main_fails_when_raw_files_are_missing(tmp_path, capsys):
    result = main(["--data-dir", str(tmp_path)])

    assert result == 1
    output = capsys.readouterr().out
    for name in DATASETS:
        assert name in output
    assert "Data check failed for:" in output


def test_main_accepts_valid_dataset_files(tmp_path, capsys):
    examples = {
        "LOAN": {
            "Customer_ID": ["C1"],
            "Loan_ID": ["L1"],
            "Loan_Cycle": [2],
            "Loan_Amount": [1000],
            "Disbursement_Date": ["2025-01-01"],
            "Loan_Status": ["CLOSED"],
        },
        "INSTALMENT": {
            "Loan_ID": ["L1"],
            "Instalment_ID": ["I1"],
            "Due_Date": ["2025-02-01"],
            "Instalment_Amount": [100],
        },
        "PAYMENT": {
            "Loan_ID": ["L1"],
            "Payment_ID": ["P1"],
            "Payment_Date": ["2025-02-01"],
            "Payment_Amount": [100],
            "Payment_Status": ["PAID"],
        },
        "BUREAU": {
            "Customer_ID": ["C1"],
            "Bureau_Date": ["2025-01-01"],
            "Active_Lender_Count": [1],
            "Total_Obligation": [200],
            "Total_Outstanding": [100],
            "Max_DPD": [0],
        },
    }
    for name, (filename, _) in DATASETS.items():
        pd.DataFrame(examples[name]).to_csv(tmp_path / filename, index=False)

    assert main(["--data-dir", str(tmp_path)]) == 0
    assert "All datasets passed schema validation." in capsys.readouterr().out
