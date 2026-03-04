"""
Extract stock ownership data from KSEI PDF into clean CSV.

Source: PT Kustodian Sentral Efek Indonesia (KSEI)
Document: Data Kepemilikan Saham Perusahaan Terbuka (di atas 1%)
Date: 27 February 2026
"""

import pdfplumber
import pandas as pd
import os
import re

# Paths
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_DIR = os.path.dirname(SCRIPT_DIR)
PDF_PATH = os.path.join(
    PROJECT_DIR,
    "Data Kepemilikan Saham Perusahaan Terbuka di atas 1%.pdf",
)
OUTPUT_DIR = os.path.join(PROJECT_DIR, "data")
OUTPUT_CSV = os.path.join(OUTPUT_DIR, "kepemilikan_saham_20260227.csv")

# Expected column names (cleaned/standardized)
COLUMNS = [
    "date",
    "share_code",
    "issuer_name",
    "investor_name",
    "investor_type",
    "local_foreign",
    "nationality",
    "domicile",
    "holdings_scripless",
    "holdings_scrip",
    "total_holding_shares",
    "percentage",
]


def clean_number(value: str) -> str:
    """Remove dot thousand separators from Indonesian-formatted numbers."""
    if value is None:
        return ""
    value = str(value).strip()
    if value == "" or value == "-":
        return ""
    # Remove dots used as thousand separators (e.g., 1.830.141.810 -> 1830141810)
    return value.replace(".", "")


def clean_percentage(value: str) -> str:
    """Convert Indonesian percentage format (comma decimal) to standard float."""
    if value is None:
        return ""
    value = str(value).strip()
    if value == "" or value == "-":
        return ""
    # Replace comma decimal separator with dot (e.g., 41,32 -> 41.32)
    return value.replace(",", ".")


def extract_data():
    """Extract all stock ownership data from the PDF."""
    all_rows = []

    print(f"Opening PDF: {PDF_PATH}")
    with pdfplumber.open(PDF_PATH) as pdf:
        total_pages = len(pdf.pages)
        print(f"Total pages: {total_pages}")

        for i, page in enumerate(pdf.pages):
            page_num = i + 1

            # Skip cover letter page (page 1)
            if page_num == 1:
                print(f"  Page {page_num}/{total_pages}: Skipping (cover letter)")
                continue

            # Extract tables from this page
            tables = page.extract_tables()

            if not tables:
                print(f"  Page {page_num}/{total_pages}: No tables found")
                continue

            page_rows = 0
            for table in tables:
                for row in table:
                    if row is None or len(row) < 10:
                        continue

                    # Skip header rows
                    first_cell = str(row[0]).strip().upper() if row[0] else ""
                    if first_cell in ("DATE", "TANGGAL", ""):
                        continue
                    # Skip rows that look like headers
                    if "DATE" in first_cell or "SHARE" in first_cell:
                        continue

                    # Validate: first cell should look like a date
                    if not re.match(r"\d{2}-\w{3}-\d{4}", first_cell):
                        continue

                    # Pad row to 12 columns if needed
                    while len(row) < 12:
                        row.append("")

                    # Clean the row
                    cleaned = [
                        str(row[0]).strip(),          # date
                        str(row[1]).strip(),          # share_code
                        str(row[2]).strip(),          # issuer_name
                        str(row[3]).strip(),          # investor_name
                        str(row[4]).strip(),          # investor_type
                        str(row[5]).strip(),          # local_foreign
                        str(row[6]).strip() if row[6] else "",  # nationality
                        str(row[7]).strip() if row[7] else "",  # domicile
                        clean_number(row[8]),         # holdings_scripless
                        clean_number(row[9]),         # holdings_scrip
                        clean_number(row[10]),        # total_holding_shares
                        clean_percentage(row[11]),    # percentage
                    ]

                    all_rows.append(cleaned)
                    page_rows += 1

            print(f"  Page {page_num}/{total_pages}: Extracted {page_rows} rows")

    return all_rows


def main():
    # Extract data
    rows = extract_data()
    print(f"\nTotal rows extracted: {len(rows)}")

    if not rows:
        print("ERROR: No data extracted! Check the PDF structure.")
        return

    # Create DataFrame
    df = pd.DataFrame(rows, columns=COLUMNS)

    # Convert numeric columns (use int64 to avoid overflow on Windows where default int is int32)
    for col in ["holdings_scripless", "holdings_scrip", "total_holding_shares"]:
        df[col] = pd.to_numeric(df[col], errors="coerce").fillna(0).astype("int64")
    df["percentage"] = pd.to_numeric(df["percentage"], errors="coerce")

    # Create output directory
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    # Save CSV
    df.to_csv(OUTPUT_CSV, index=False)
    print(f"\nCSV saved to: {OUTPUT_CSV}")
    print(f"Shape: {df.shape}")
    print(f"\nFirst 5 rows:")
    print(df.head().to_string())

    # Print summary stats
    print(f"\nUnique issuers (share codes): {df['share_code'].nunique()}")
    print(f"Unique investors: {df['investor_name'].nunique()}")
    print(f"\nInvestor type distribution:")
    print(df["investor_type"].value_counts().to_string())
    print(f"\nLocal/Foreign distribution:")
    print(df["local_foreign"].value_counts().to_string())


if __name__ == "__main__":
    main()
