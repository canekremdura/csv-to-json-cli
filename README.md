# 📊 CSV to JSON CLI Converter

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![CLI](https://img.shields.io/badge/Tool-CLI-orange.svg)
![Data](https://img.shields.io/badge/Data-Conversion-green.svg)

A fast, lightweight Command Line Interface (CLI) tool written in Python to easily convert your CSV (Comma Separated Values) files into structured JSON (JavaScript Object Notation) formats.

## 🌟 Features

*   **Fast Conversion:** Quickly process small to medium-sized CSV files.
*   **Terminal Ready:** Built to be executed natively from your terminal/command line.
*   **No Heavy Dependencies:** Uses built-in Python libraries where possible for maximum compatibility.
*   **Clean Output:** Generates perfectly formatted and indented JSON files.

## ⚙️ Installation

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/canekremdura/csv-to-json-cli.git
    cd csv-to-json-cli
    ```

2.  **Ensure Python is installed:**
    Make sure you have Python 3 installed on your system.
    ```bash
    python --version
    ```

## 🚀 Usage

Run the script from your terminal, providing the input CSV file and the desired output JSON file name.

```bash
python converter.py input.csv output.json
```
*(Note: Replace `converter.py` with the actual script name if different).*

The tool will parse the columns from `input.csv` and generate a list of JSON objects in `output.json`.

## 🤝 Contributing

Feel free to fork this project and submit pull requests if you want to add features like custom delimiters, specific encodings, or large-file streaming support!
