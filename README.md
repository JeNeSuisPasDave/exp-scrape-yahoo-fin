# Yahoo Finance Cash Flow Scraper

A command-line Python program that scrapes TTM (Trailing Twelve Months) Operating Cash Flow and Free Cash Flow values from Yahoo Finance for a specific stock symbol.

## Three Versions Available

Due to Yahoo Finance's bot detection, three versions are provided:

1. **yfinance version (RECOMMENDED)** - Most reliable, uses official library
2. **Selenium version** - Uses browser automation, works when API fails
3. **BeautifulSoup version** - Direct HTTP requests with improved headers

## Installation

### For yfinance version (recommended):
```bash
pip install yfinance
```

### For Selenium version:
```bash
pip install selenium
```
You'll also need Chrome/Chromium browser and ChromeDriver installed.

### For BeautifulSoup version:
```bash
pip install requests beautifulsoup4
```

### Install all dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Using yfinance (recommended):

**Single symbol:**
```bash
python yahoo_cashflow_scraper_yfinance.py AAPL
```

**Multiple symbols from a file:**
```bash
python yahoo_cashflow_scraper_yfinance.py symbols.txt
```

**Multiple symbols with delay between requests:**
```bash
python yahoo_cashflow_scraper_yfinance.py symbols.txt --delay 2
```

The symbols file should contain one stock symbol per line:
```
AAPL
MSFT
GOOGL
# Comments are supported
AMZN
```

### Using Selenium:
```bash
python yahoo_cashflow_scraper_selenium.py AAPL
```

### Using BeautifulSoup:
```bash
python yahoo_cashflow_scraper.py AAPL
```

Replace `AAPL` with any valid stock ticker symbol (e.g., MSFT, GOOGL, TSLA).

## Troubleshooting 404 Errors

If you're getting 404 errors:

1. **Try the yfinance version first** - It's the most reliable and doesn't scrape HTML
2. **Use the Selenium version** - It mimics a real browser more accurately
3. **Check if the stock symbol is valid** - Try visiting the URL in your browser
4. **Rate limiting** - Wait a few minutes between requests
5. **IP blocking** - Yahoo may temporarily block your IP; try again later or use a VPN

The updated BeautifulSoup version includes:
- More complete browser headers
- Session management with cookies
- Initial visit to homepage before scraping

## Output

All versions output data in CSV format:

```
Symbol,Operating Cash Flow (TTM),Free Cash Flow (TTM)
AAPL,110,582,000,99,584,000
```

## Examples

```bash
# Get Apple's cash flow data (single symbol)
python yahoo_cashflow_scraper_yfinance.py AAPL

# Get Microsoft's cash flow data
python yahoo_cashflow_scraper_yfinance.py MSFT

# Get data for multiple symbols from a file
python yahoo_cashflow_scraper_yfinance.py symbols.txt

# Get data with 2 second delay between each symbol
python yahoo_cashflow_scraper_yfinance.py symbols.txt --delay 2

# Save output to a CSV file
python yahoo_cashflow_scraper_yfinance.py AAPL > apple_cashflow.csv

# Save multiple symbols to CSV
python yahoo_cashflow_scraper_yfinance.py symbols.txt > stocks_data.csv
```

## Command Line Options

```
positional arguments:
  input                 Stock ticker symbol (e.g., AAPL) or path to file containing list of symbols

optional arguments:
  -h, --help            show this help message and exit
  -d DELAY, --delay DELAY
                        Seconds to wait between fetching data for each symbol (default: 0)
```

## Notes

- **yfinance version**: Most reliable, accesses Yahoo Finance API directly
- **Selenium version**: Requires Chrome/ChromeDriver, slower but very reliable
- **BeautifulSoup version**: Fastest but may be blocked by Yahoo's anti-bot measures
- Values are displayed in raw numbers (you can divide by 1000 for thousands)
- If data cannot be retrieved, "N/A" will be shown for that field
- The program exits with code 1 if no data could be retrieved

## Disclaimer

This tool is for educational purposes. Web scraping may be subject to Yahoo Finance's terms of service. The yfinance library is recommended as it uses Yahoo's API in compliance with their terms.
