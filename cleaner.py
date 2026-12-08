import argparse
import csv
import os


def clean_csv(input_path: str, output_path: str) -> None:
    if not os.path.exists(input_path):
        print(f"Error: Input file '{input_path}' nahi mili.")
        return

    total_rows = 0
    empty_removed = 0
    duplicates_removed = 0
    seen_rows = set()
    cleaned_rows = []

    with open(input_path, mode="r", encoding="utf-8-sig", newline="") as infile:
        reader = csv.reader(infile)

        try:
            raw_headers = next(reader)
        except StopIteration:
            print("Error: CSV file bilkul khaali hai.")
            return

        cleaned_headers = [h.strip() for h in raw_headers]
        cleaned_rows.append(cleaned_headers)

        for row in reader:
            total_rows += 1
            trimmed_row = [cell.strip() for cell in row]

            # Agar poori row khaali hai toh skip karo
            if not any(trimmed_row):
                empty_removed += 1
                continue

            # Duplicate check (case-insensitive)
            signature = tuple(cell.lower() for cell in trimmed_row)
            if signature in seen_rows:
                duplicates_removed += 1
                continue

            seen_rows.add(signature)
            cleaned_rows.append(trimmed_row)

    output_dir = os.path.dirname(output_path)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)

    with open(output_path, mode="w", encoding="utf-8", newline="") as outfile:
        writer = csv.writer(outfile)
        writer.writerows(cleaned_rows)

    print("\n=== CSV Cleaning Report ===")
    print(f"Total data rows read : {total_rows}")
    print(f"Empty rows removed   : {empty_removed}")
    print(f"Duplicates removed   : {duplicates_removed}")
    print(f"Clean rows saved     : {len(cleaned_rows) - 1}")
    print(f"Output file          : {output_path}\n")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Clean messy CSV files by trimming spaces, removing empty rows, and removing duplicates."
    )
    parser.add_argument("--input", required=True, help="Path to messy CSV file")
    parser.add_argument("--output", default="cleaned_data.csv", help="Path for output CSV file")
    args = parser.parse_args()

    clean_csv(args.input, args.output)


if __name__ == "__main__":
    main()