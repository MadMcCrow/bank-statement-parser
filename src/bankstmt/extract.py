#!/usr/bin/env python3
# Detect operations in a bank statement

# standard python library
from argparse import ArgumentParser
from pathlib import Path

# pdf parser lib (provided by uv)
import pdfplumber #pyright: ignore [reportMissingImports]

# TODO : import this from config
FIELDS = {
    "COTISATION" : None,
    "CARTE": None,
    "VIR" : None,
    "POUR:": lambda s: s[5:].strip(),
    "REF:": None,
    "REMISE:": None,
    "MOTIF:": lambda s: s[6:].strip(),
}

# TODO : import this from config
PDF_TABLE_DETECT_SETTINGS = {
    "vertical_strategy": "lines_strict",
    "horizontal_strategy": "text",
    "text_x_tolerance": 1,
    "text_y_tolerance": 5,
}

def extract_operations(pdfpath : Path):
    """
    extract operations from a pdf
    """
    if not pdfpath.exists() :
        raise FileNotFoundError(f"path {pdfpath} does not exists")

    # open the pdf and try to detect
    rows = []
    with pdfplumber.open(pdfpath) as pdf:
        for page in pdf.pages:
            table = page.extract_table(PDF_TABLE_DETECT_SETTINGS)
            if table:
                rows.extend(table)

    # convert the raw data into a list of operations :
    operations = []
    current = None
    for row in rows:
        try :
            row = [c.strip() if c else "" for c in row]
            # Empty row == transaction finished
            if not any(row):
                if current:
                    operations.append(current)
                    current = None
                continue

            # New transaction
            if row[0]:
                if current:
                    operations.append(current)

                current = {
                    "date": row[0],
                    "debit": row[3].replace('.', '').replace(',','.'),
                    "credit" : row[4].replace('.', '').replace(',','.'),
                    "details": [row[2]]
                }
                continue
            # operation details
            if current:
                text = row[2]
                for prefix, transform in FIELDS.items():
                    if text.startswith(prefix):
                        if transform is not None :
                            current["details"].append(transform(text))
                        else:
                            current["details"].append(text)
                        break
        # ignore errors but print them
        except Exception as E:
            print(f"Error : {E}")
            pass
    return operations

def main():
    """
        just print the output
    """
    parser = ArgumentParser("bankstmt-printops", description="print ops")
    parser.add_argument("pdf_paths", nargs='+')
    parser.add_argument("--output", "-o", required=True)
    args = parser.parse_args()
    ops = [op for path in args.pdf_paths for op in extract_operations(Path(path))]
    print(f"registered {len(ops)} operations")
    print(ops)


if __name__ == "__main__":
    main()
