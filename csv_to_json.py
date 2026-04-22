#!/usr/bin/env python3
"""
CSV to JSON Converter CLI

A simple command-line tool to convert CSV files to JSON format.
"""

import argparse
import csv
import json
import sys
from pathlib import Path


def convert_csv_to_json(csv_file: str, output_file: str = None, delimiter: str = ',', encoding: str = 'utf-8', pretty: bool = False) -> dict:
    """
    Convert a CSV file to JSON format.
    
    Args:
        csv_file: Path to the input CSV file
        output_file: Path to the output JSON file (optional)
        delimiter: CSV delimiter character (default: comma)
        encoding: File encoding (default: utf-8)
        pretty: If True, output formatted JSON with indentation
    
    Returns:
        dict: The converted JSON data
    """
    csv_path = Path(csv_file)
    
    if not csv_path.exists():
        print(f"Error: File '{csv_file}' not found.", file=sys.stderr)
        sys.exit(1)
    
    data = []
    
    try:
        with open(csv_path, 'r', encoding=encoding, newline='') as csvfile:
            reader = csv.DictReader(csvfile, delimiter=delimiter)
            for row in reader:
                data.append(dict(row))
    except Exception as e:
        print(f"Error reading CSV file: {e}", file=sys.stderr)
        sys.exit(1)
    
    # Write to file if output path is provided
    if output_file:
        try:
            with open(output_file, 'w', encoding=encoding) as jsonfile:
                indent = 2 if pretty else None
                json.dump(data, jsonfile, indent=indent, ensure_ascii=False)
            print(f"✓ Successfully converted '{csv_file}' to '{output_file}'")
            print(f"  Total records: {len(data)}")
        except Exception as e:
            print(f"Error writing JSON file: {e}", file=sys.stderr)
            sys.exit(1)
    else:
        # Print to stdout
        indent = 2 if pretty else None
        print(json.dumps(data, indent=indent, ensure_ascii=False))
    
    return data


def main():
    parser = argparse.ArgumentParser(
        description='Convert CSV files to JSON format.',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog='''
Examples:
  %(prog)s input.csv
  %(prog)s input.csv -o output.json
  %(prog)s input.csv -o output.json --pretty
  %(prog)s input.csv -d ";" --encoding latin-1
        '''
    )
    
    parser.add_argument('csv_file', help='Input CSV file path')
    parser.add_argument('-o', '--output', help='Output JSON file path (default: stdout)')
    parser.add_argument('-d', '--delimiter', default=',', help='CSV delimiter (default: comma)')
    parser.add_argument('-e', '--encoding', default='utf-8', help='File encoding (default: utf-8)')
    parser.add_argument('-p', '--pretty', action='store_true', help='Pretty print JSON with indentation')
    
    args = parser.parse_args()
    
    convert_csv_to_json(
        csv_file=args.csv_file,
        output_file=args.output,
        delimiter=args.delimiter,
        encoding=args.encoding,
        pretty=args.pretty
    )


if __name__ == '__main__':
    main()
