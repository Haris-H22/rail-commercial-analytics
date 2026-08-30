from pathlib import Path
import pandas as pd


# Find the project root
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Location of the raw ORR datasets
RAW_DATA = PROJECT_ROOT / "data" / "raw"


def inspect_file(file_path):
    print("\n" + "=" * 70)
    print(f"FILE: {file_path.name}")
    print("=" * 70)

    # Get the spreadsheet sheets
    excel_file = pd.ExcelFile(
        file_path,
        engine="odf"
    )

    print("\nSHEETS:")

    for sheet in excel_file.sheet_names:

        print(f"\n  - {sheet}")

        # Read the sheet without assuming the first row is a header
        df = pd.read_excel(
            file_path,
            sheet_name=sheet,
            header=None,
            engine="odf"
        )

        print(f"    Rows: {df.shape[0]}")
        print(f"    Columns: {df.shape[1]}")

        print("\n    First 10 rows:")

        print(
            df.head(10).to_string(
                index=False,
                header=False
            )
        )


# Find every ODS file in data/raw
ods_files = list(RAW_DATA.glob("*.ods"))

print(f"Found {len(ods_files)} ODS file(s).")

for file in ods_files:
    inspect_file(file)


print("\n" + "=" * 70)
print("INSPECTION COMPLETE")
print("=" * 70)