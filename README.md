# Yahoo Finance Cash Flow Scraper

A command-line Python program that scrapes TTM (Trailing Twelve Months) Operating Cash Flow and Free Cash Flow values from Yahoo Finance for a specific stock symbol.

## Installation

1. Install the required dependencies:
```bash
pip install -r requirements.txt
```

Or install manually:
```bash
pip install requests beautifulsoup4
```

## Usage

Run the script with a stock symbol as an argument:

```bash
python yahoo_cashflow_scraper.py AAPL
```

Replace `AAPL` with any valid stock ticker symbol (e.g., MSFT, GOOGL, TSLA).

### Making the script executable (Linux/Mac)

```bash
chmod +x yahoo_cashflow_scraper.py
./yahoo_cashflow_scraper.py AAPL
```

## Output

The program outputs data in CSV format:

```
Symbol,Operating Cash Flow (TTM),Free Cash Flow (TTM)
AAPL,110,582,000,99,584,000
```

## Examples

```bash
# Get Apple's cash flow data
python yahoo_cashflow_scraper.py AAPL

# Get Microsoft's cash flow data
python yahoo_cashflow_scraper.py MSFT

# Save output to a CSV file
python yahoo_cashflow_scraper.py AAPL > apple_cashflow.csv
```

## Notes

- The scraper includes a User-Agent header to avoid being blocked by Yahoo Finance
- Values are displayed in thousands (as shown on Yahoo Finance)
- If data cannot be retrieved, "N/A" will be shown for that field
- The program exits with code 1 if no data could be retrieved

## Disclaimer

This tool is for educational purposes. Web scraping may be subject to Yahoo Finance's terms of service. Consider using their official API for production use.
