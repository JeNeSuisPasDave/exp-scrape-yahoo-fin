#!/usr/bin/env python3
"""
Yahoo Finance Cash Flow Scraper (Selenium version)
Scrapes TTM Operating Cash Flow and Free Cash Flow for a given stock symbol.
Uses Selenium to handle JavaScript-rendered content.
"""

import sys
import argparse
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
from selenium.common.exceptions import TimeoutException, NoSuchElementException


def scrape_cash_flow_selenium(symbol):
    """
    Scrape cash flow data from Yahoo Finance using Selenium.
    
    Args:
        symbol: Stock ticker symbol
        
    Returns:
        tuple: (operating_cash_flow, free_cash_flow) or (None, None) if not found
    """
    url = f"https://finance.yahoo.com/quote/{symbol}/cash-flow/"
    
    # Set up Chrome options
    chrome_options = Options()
    chrome_options.add_argument('--headless')  # Run in background
    chrome_options.add_argument('--no-sandbox')
    chrome_options.add_argument('--disable-dev-shm-usage')
    chrome_options.add_argument('--disable-blink-features=AutomationControlled')
    chrome_options.add_argument('--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36')
    
    driver = None
    try:
        driver = webdriver.Chrome(options=chrome_options)
        driver.get(url)
        
        # Wait for the page to load
        time.sleep(3)
        
        operating_cash_flow = None
        free_cash_flow = None
        
        # Try to find the cash flow table
        try:
            # Wait for financial data to load
            WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.TAG_NAME, "table"))
            )
            
            # Get all rows
            rows = driver.find_elements(By.CSS_SELECTOR, "div[class*='row']")
            
            for row in rows:
                try:
                    row_text = row.text
                    
                    if 'Operating Cash Flow' in row_text:
                        # Extract the first numeric value
                        parts = row_text.split('\n')
                        if len(parts) > 1:
                            operating_cash_flow = parts[1] if parts[1] != '--' else None
                    
                    elif 'Free Cash Flow' in row_text:
                        parts = row_text.split('\n')
                        if len(parts) > 1:
                            free_cash_flow = parts[1] if parts[1] != '--' else None
                except:
                    continue
            
            # Alternative method: find specific elements
            if not operating_cash_flow or not free_cash_flow:
                page_source = driver.page_source
                
                # Simple text search in page source
                if 'Operating Cash Flow' in page_source and not operating_cash_flow:
                    # This is a fallback - may need manual verification
                    pass
                    
        except TimeoutException:
            print(f"Timeout waiting for page to load", file=sys.stderr)
        
        return operating_cash_flow, free_cash_flow
        
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        return None, None
    finally:
        if driver:
            driver.quit()


def main():
    parser = argparse.ArgumentParser(
        description='Scrape TTM Operating Cash Flow and Free Cash Flow from Yahoo Finance (Selenium version)'
    )
    parser.add_argument('symbol', help='Stock ticker symbol (e.g., AAPL, MSFT)')
    
    args = parser.parse_args()
    symbol = args.symbol.upper()
    
    # Scrape the data
    operating_cf, free_cf = scrape_cash_flow_selenium(symbol)
    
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
