#!/usr/bin/env python3
# the stm2csv entrypoint

# standard python deps
from argparse import ArgumentParser
from pathlib import Path
from csv import writer, QUOTE_NONNUMERIC
from typing import Dict, List

# import our helpers
from .extract import extract_operations
from .paths import list_paths

def write_to_csv(operations : List[Dict], export_path : Path):
    """
    turn operations into a csv
    """
    with open(export_path, 'w', newline='') as csvfile:
        w = writer(csvfile, quoting=QUOTE_NONNUMERIC)
        for ope in operations :
            w.writerow([ope['date'], (' '.join(ope['details'])), ope['debit'], ope['credit']])


def main():
    parser = ArgumentParser("stm2csv", description="batch turn multiple banks pdf in a single csv")
    parser.add_argument("pdfs", nargs='+')
    parser.add_argument("--output", "-o", required=True)
    args = parser.parse_args()
    paths = list_paths(args.pdfs)
    ops = [op for p in paths for op in extract_operations(p)]
    write_to_csv(ops, args.output)
    print(f"registered {len(ops)} operations")

if __name__ == "__main__":
    main()
