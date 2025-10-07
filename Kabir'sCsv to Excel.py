"""
CSV to Excel Converter
----------------------

A clean and efficient Python script that converts CSV files to Excel format (.xlsx)
using the pandas library.

Features:
    ✅ Modern and minimal code
    ✅ Error handling for missing files or invalid formats
    ✅ File picker (GUI) for easy selection
    

Author: Kabir
license: MIT
"""

import pandas as pd
from tkinter import filedialog, Tk
import os
import sys

def convert_csv_to_excel(csv_path: str) -> str:
    """
    Converts a CSV file to Excel format (.xlsx)

    Args:
        csv_path (str): Path to the CSV file

    Returns:
        str: Path to the generated Excel file
    """
    try:
        df = pd.read_csv(csv_path)
        excel_path = os.path.splitext(csv_path)[0] + ".xlsx"
        df.to_excel(excel_path, index=False)
        return excel_path
    except Exception as e:
        raise Exception(f"Error while converting: {e}")

def main():
    print("=" * 50)
    print("📄  CSV → Excel Converter")
    print("=" * 50)
    print("Select a CSV file to convert...\n")

    # Hide root Tkinter window
    root = Tk()
    root.withdraw()

    csv_file = filedialog.askopenfilename(
        title="Select CSV file",
        filetypes=[("CSV files", "*.csv")],
    )

    if not csv_file:
        print("⚠️  No file selected. Exiting.")
        sys.exit()

    try:
        excel_file = convert_csv_to_excel(csv_file)
        print(f"✅ Successfully converted!\nOutput File: {excel_file}")
    except Exception as e:
        print(f"❌ Conversion failed: {e}")

if __name__ == "__main__":
    main()