# Smart CSV Data Cleaner

A lightweight Python CLI utility that cleans messy CSV files by trimming extra spaces, removing empty rows, and filtering duplicate entries.

## Features
- Trims leading/trailing whitespace from headers and cells.
- Skips completely blank rows.
- Removes duplicate rows (case-insensitive matching).
- Prints a clean summary report and writes the cleaned CSV.

## Usage

```bash
python cleaner.py --input sample_messy.csv --output cleaned_data.csv