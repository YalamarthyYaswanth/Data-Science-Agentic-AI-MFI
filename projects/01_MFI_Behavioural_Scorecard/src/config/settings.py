from pathlib import Path

# ============================================================
# PROJECT ROOT
# ============================================================

PROJECT_ROOT = Path(__file__).resolve().parents[2]

DATA_DIR = PROJECT_ROOT / "data"

RAW_DATA_DIR = DATA_DIR / "raw"

INTERIM_DATA_DIR = DATA_DIR / "interim"

PROCESSED_DATA_DIR = DATA_DIR / "processed"

REPORTS_DIR = PROJECT_ROOT / "reports"

MODELS_DIR = PROJECT_ROOT / "models"

# ============================================================
# DATA FILES
# ============================================================

LOAN_FILE = RAW_DATA_DIR / "loan_data.csv"

INSTALMENT_FILE = RAW_DATA_DIR / "instalment_data.csv"

PAYMENT_FILE = RAW_DATA_DIR / "payment_data.csv"

BUREAU_FILE = RAW_DATA_DIR / "bureau_data.csv"

# ============================================================
# MODELLING CONFIGURATION
# ============================================================

TARGET_NAME = "BAD_30DPD"

TARGET_DPD_THRESHOLD = 30

TARGET_WINDOW_MONTHS = 6

MINIMUM_LOAN_CYCLE = 2

# ============================================================
# DATE CONFIGURATION
# ============================================================

DATE_FORMAT = None

# ============================================================
# CREATE REQUIRED DIRECTORIES
# ============================================================

for directory in [
    RAW_DATA_DIR,
    INTERIM_DATA_DIR,
    PROCESSED_DATA_DIR,
    REPORTS_DIR,
    MODELS_DIR
]:
    directory.mkdir(parents=True, exist_ok=True)