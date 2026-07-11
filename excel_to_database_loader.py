import pandas as pd
from pathlib import Path
from sqlalchemy import create_engine

# =========================================================
# USER CONFIGURATION
# =========================================================

# Database connection string
# Example (PostgreSQL):
# "postgresql+psycopg://user:password@host:port/database"
DATABASE_URL = "postgresql+psycopg://user:password@host:port/database"

# Path to the folder containing Excel files
# Example:
# Path("/path/to/excel/files")
EXCEL_FOLDER = Path("PATH_TO_EXCEL_FOLDER")

# File extensions to be processed
VALID_EXTENSIONS = [".xlsx"]

# Behavior when the target table already exists:
# "replace" = drop and recreate
# "append"  = insert new records
IF_EXISTS_BEHAVIOR = "replace"


# =========================================================
# DATABASE CONNECTION
# =========================================================

engine = create_engine(DATABASE_URL)


# =========================================================
# VALIDATE EXCEL FOLDER
# =========================================================

if not EXCEL_FOLDER.exists():
    raise FileNotFoundError(
        "The folder configured in EXCEL_FOLDER does not exist."
    )

print(f"📂 Processing Excel files from: {EXCEL_FOLDER}")


# =========================================================
# PROCESS EACH EXCEL FILE
# =========================================================

for file_path in EXCEL_FOLDER.iterdir():

    # Skip files that are not valid Excel files
    if file_path.suffix.lower() not in VALID_EXTENSIONS:
        continue

    try:
        print(f"➡️ Reading file: {file_path.name}")

        # Table name will be based on the file name
        # Example: SALES_2024.xlsx -> sales_2024
        table_name = file_path.stem.lower()

        # Read Excel file into a DataFrame
        df = pd.read_excel(file_path)

        # Skip empty files
        if df.empty:
            print(f"⚠️ Empty file skipped: {file_path.name}")
            continue

        # Load DataFrame into the database
        df.to_sql(
            name=table_name,
            con=engine,
            if_exists=IF_EXISTS_BEHAVIOR,
            index=False
        )

        print(f"✅ Table '{table_name}' loaded successfully")

    except Exception as error:
        print(
            f"❌ Error processing file {file_path.name}: {error}"
        )


print("🎉 Process completed successfully")
