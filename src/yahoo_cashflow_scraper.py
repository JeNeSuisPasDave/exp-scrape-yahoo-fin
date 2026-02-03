#!/usr/bin/env python3
"""
Yahoo Finance Cash Flow Scraper
Scrapes TTM Operating Cash Flow and Free Cash Flow for a given stock symbol.
"""

import sys
import argparse
import requests
from bs4 import BeautifulSoup
import re


def scrape_cash_flow(symbol):
    """
    Scrape cash flow data from Yahoo Finance.
    
    Args:
        symbol: Stock ticker symbol
        
    Returns:
        tuple: (operating_cash_flow, free_cash_flow) or (None, None) if not found
    """
    url = f"https://finance.yahoo.com/quote/{symbol}/cash-flow/"
    
    # More complete headers to mimic a real browser
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
        'Accept-Language': 'en-US,en;q=0.9',
        'Accept-Encoding': 'gzip, deflate, br',
        'DNT': '1',
        'Connection': 'keep-alive',
        'Upgrade-Insecure-Requests': '1',
        'Sec-Fetch-Dest': 'document',
        'Sec-Fetch-Mode': 'navigate',
        'Sec-Fetch-Site': 'none',
        'Cache-Control': 'max-age=0',
    }
    
    # Create a session to maintain cookies
    session = requests.Session()
    session.headers.update(headers)
    
    try:
        # First, visit the main page to get cookies
        session.get('https://finance.yahoo.com/', timeout=10)
        
        # Now request the cash flow page
        response = session.get(url, timeout=10)
        response.raise_for_status()
        
        soup = BeautifulSoup(response.content, 'html.parser')
        
        # Initialize values
        operating_cash_flow = None
        free_cash_flow = None
        
        # Find all rows in the financial table
        rows = soup.find_all('div', class_=re.compile('row'))
        
        for row in rows:
            # Get the row title/label
            title_elem = row.find('div', class_=re.compile('rowTitle'))
            if not title_elem:
                continue
                
            title_text = title_elem.get_text(strip=True)
            
            # Look for Operating Cash Flow
            if 'Operating Cash Flow' in title_text or 'OperatingCashFlow' in title_text.replace(' ', ''):
                # Get the TTM value (usually the first column after the title)
                value_divs = row.find_all('div', class_=re.compile('column'))
                if value_divs and len(value_divs) > 0:
                    operating_cash_flow = value_divs[0].get_text(strip=True)
            
            # Look for Free Cash Flow
            elif 'Free Cash Flow' in title_text or 'FreeCashFlow' in title_text.replace(' ', ''):
                value_divs = row.find_all('div', class_=re.compile('column'))
                if value_divs and len(value_divs) > 0:
                    free_cash_flow = value_divs[0].get_text(strip=True)
        
        # If the above method didn't work, try alternative parsing
        if not operating_cash_flow or not free_cash_flow:
            # Try finding by exact text matching in spans or divs
            all_text_elements = soup.find_all(['span', 'div'])
            
            for i, elem in enumerate(all_text_elements):
                text = elem.get_text(strip=True)
                
                if text == 'Operating Cash Flow' or text == 'OperatingCashFlow':
                    # Look for the next sibling or nearby elements with numbers
                    parent = elem.find_parent()
                    if parent:
                        numbers = parent.find_all(string=re.compile(r'[-\d,]+'))
                        if numbers and not operating_cash_flow:
                            operating_cash_flow = numbers[0].strip()
                
                elif text == 'Free Cash Flow' or text == 'FreeCashFlow':
                    parent = elem.find_parent()
                    if parent:
                        numbers = parent.find_all(string=re.compile(r'[-\d,]+'))
                        if numbers and not free_cash_flow:
                            free_cash_flow = numbers[0].strip()
        
        return operating_cash_flow, free_cash_flow
        
    except requests.RequestException as e:
        print(f"Error fetching data: {e}", file=sys.stderr)
        return None, None
    except Exception as e:
        print(f"Error parsing data: {e}", file=sys.stderr)
        return None, None


def main():
    parser = argparse.ArgumentParser(
        description='Scrape TTM Operating Cash Flow and Free Cash Flow from Yahoo Finance'
    )
    parser.add_argument('symbol', help='Stock ticker symbol (e.g., AAPL, MSFT)')
    
    args = parser.parse_args()
    symbol = args.symbol.upper()
    
    # Scrape the data
    operating_cf, free_cf = scrape_cash_flow(symbol)
    
    # Output in CSV format
    print("Symbol,Operating Cash Flow (TTM),Free Cash Flow (TTM)")
    
    ocf_value = operating_cf if operating_cf else "N/A"
    fcf_value = free_cf if free_cf else "N/A"
    
    print(f"{symbol},{ocf_value},{fcf_value}")
    
    # Exit with error code if data not found
    if not operating_cf and not free_cf:
        sys.exit(1)


if __name__ == "__main__":
    main()
