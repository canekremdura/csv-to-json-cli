# CSV to JSON Converter CLI

A simple command-line tool to convert CSV files to JSON format.

## Features

- ✅ Convert CSV to JSON
- ✅ Custom delimiter support (comma, semicolon, tab, etc.)
- ✅ Custom encoding support (utf-8, latin-1, etc.)
- ✅ Pretty print option for formatted JSON
- ✅ Output to file or stdout

## Installation

No installation required! Just clone this repository:

```bash
git clone https://github.com/canekremdura/csv-to-json-cli.git
cd csv-to-json-cli
```

### Make Executable (Optional)

```bash
chmod +x csv_to_json.py
```

## Usage

### Basic Conversion

```bash
# Output to stdout
python csv_to_json.py input.csv

# Output to file
python csv_to_json.py input.csv -o output.json
```

### Advanced Options

```bash
# Pretty print with indentation
python csv_to_json.py input.csv -o output.json --pretty

# Custom delimiter (semicolon)
python csv_to_json.py input.csv -d ";" -o output.json

# Custom encoding
python csv_to_json.py input.csv --encoding latin-1 -o output.json

# Combine options
python csv_to_json.py input.csv -o output.json -d ";" --pretty
```

### Help

```bash
python csv_to_json.py --help
```

## Examples

### Example 1: Basic Conversion

**Input (example.csv):**
```csv
name,email,age,city
John Doe,john@example.com,30,New York
Jane Smith,jane@example.com,25,London
```

**Command:**
```bash
python csv_to_json.py example.csv -o output.json --pretty
```

**Output (output.json):**
```json
[
  {
    "name": "John Doe",
    "email": "john@example.com",
    "age": "30",
    "city": "New York"
  },
  {
    "name": "Jane Smith",
    "email": "jane@example.com",
    "age": "25",
    "city": "London"
  }
]
```

### Example 2: Semicolon Delimited CSV

```bash
python csv_to_json.py data.csv -d ";" -o output.json
```

## Requirements

- Python 3.6+
- No external dependencies (uses only standard library)

## License

MIT License - See [LICENSE](LICENSE) file for details.

## Author

**Can Ekrem Dura**

[GitHub Profile](https://github.com/canekremdura)

---

*Check out my other projects:*
- [Mackolik-Bot](https://github.com/canekremdura/Mackolik-Bot) - Football match data scraper
- [Tjk-Bot](https://github.com/canekremdura/Tjk-Bot) - Horse racing results bot
- [wp-custom-variation-swatches](https://github.com/canekremdura/wp-custom-variation-swatches) - WooCommerce product swatches
