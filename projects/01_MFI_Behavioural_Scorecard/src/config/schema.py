# ============================================================
# EXPECTED DATA SCHEMAS
# ============================================================

LOAN_SCHEMA = {

    "Customer_ID": "string",

    "Loan_ID": "string",

    "Loan_Cycle": "numeric",

    "Loan_Amount": "numeric",

    "Disbursement_Date": "datetime",

    "Loan_Status": "string"

}

INSTALMENT_SCHEMA = {

    "Loan_ID": "string",

    "Instalment_ID": "string",

    "Due_Date": "datetime",

    "Instalment_Amount": "numeric"

}

PAYMENT_SCHEMA = {

    "Loan_ID": "string",

    "Payment_ID": "string",

    "Payment_Date": "datetime",

    "Payment_Amount": "numeric",

    "Payment_Status": "string"

}

BUREAU_SCHEMA = {

    "Customer_ID": "string",

    "Bureau_Date": "datetime",

    "Active_Lender_Count": "numeric",

    "Total_Obligation": "numeric",

    "Total_Outstanding": "numeric",

    "Max_DPD": "numeric"

}