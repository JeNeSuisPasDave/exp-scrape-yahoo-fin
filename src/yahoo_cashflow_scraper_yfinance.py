#!/usr/bin/env python3
"""
Yahoo Finance Cash Flow Scraper (yfinance version)
Scrapes TTM Operating Cash Flow and Free Cash Flow for a given stock symbol.
Uses the yfinance library for reliable data access.
Supports single symbol or multiple symbols from a file.
"""

import sys
import argparse
import time
import os
import yfinance as yf


def get_cash_flow_yfinance(symbol):
    """
    Get cash flow data and balance sheet data using yfinance library.
    
    Args:
        symbol: Stock ticker symbol
        
    Returns:
        tuple: (operating_cash_flow, free_cash_flow, net_income, basic_shares, diluted_shares) or (None, None, None, None, None) if not found
    """
    try:
        # Create ticker object
        ticker = yf.Ticker(symbol)
        
        # Get quarterly cash flow statement
        cash_flow = ticker.quarterly_cashflow
        
        if cash_flow is None or cash_flow.empty:
            print(f"No cash flow data available for {symbol}", file=sys.stderr)
            return None, None, None, None, None
        
        # Get the most recent 4 quarters (columns are sorted with most recent first)
        num_quarters = min(4, len(cash_flow.columns))
        if num_quarters < 4:
            print(f"Warning: Only {num_quarters} quarters of data available for {symbol}", file=sys.stderr)
        
        recent_quarters = cash_flow.columns[:num_quarters]
        
        operating_cash_flow = None
        free_cash_flow = None
        
        # Look for Operating Cash Flow
        # Different possible row names
        ocf_labels = ['Operating Cash Flow', 'Total Cash From Operating Activities', 
                      'OperatingCashFlow', 'Cash From Operations']
        
        for label in ocf_labels:
            if label in cash_flow.index:
                # Sum the most recent 4 quarters
                operating_cash_flow = cash_flow.loc[label, recent_quarters].sum()
                break
        
        # Look for Free Cash Flow
        fcf_labels = ['Free Cash Flow', 'FreeCashFlow']
        
        for label in fcf_labels:
            if label in cash_flow.index:
                # Sum the most recent 4 quarters
                free_cash_flow = cash_flow.loc[label, recent_quarters].sum()
                break
        
        # If Free Cash Flow is not directly available, calculate it
        # FCF = Operating Cash Flow - Capital Expenditure
        if free_cash_flow is None and operating_cash_flow is not None:
            capex_labels = ['Capital Expenditure', 'Capital Expenditures', 
                           'CapitalExpenditure', 'CapEx']
            for label in capex_labels:
                if label in cash_flow.index:
                    # Sum the capital expenditures for the 4 quarters
                    capex = cash_flow.loc[label, recent_quarters].sum()
                    # Capital Expenditure is usually negative, but sometimes stored as positive
                    # Free Cash Flow = OCF - |CapEx|
                    free_cash_flow = operating_cash_flow - abs(capex)
                    break
        
        # Get quarterly income statement for Net Income and share counts
        income_stmt = ticker.quarterly_income_stmt
        
        net_income = None
        basic_shares = None
        diluted_shares = None
        
        if income_stmt is not None and not income_stmt.empty:
            # Use the same quarters as cash flow
            income_quarters = income_stmt.columns[:num_quarters]
            
            # Look for Net Income Common Stockholders
            net_income_labels = ['Net Income Common Stockholders', 'Net Income', 
                                'NetIncomeCommonStockholders', 'Net Income Available To Common Shareholders']
            
            for label in net_income_labels:
                if label in income_stmt.index:
                    net_income = income_stmt.loc[label, income_quarters].sum()
                    break
            
            # Look for Basic Average Shares
            basic_shares_labels = ['Basic Average Shares', 'BasicAverageShares', 
                                  'Ordinary Shares Number', 'Share Issued']
            
            for label in basic_shares_labels:
                if label in income_stmt.index:
                    # For share counts, take the most recent quarter (not sum)
                    basic_shares = income_stmt.loc[label, income_quarters[0]]
                    break
            
            # Look for Diluted Average Shares
            diluted_shares_labels = ['Diluted Average Shares', 'DilutedAverageShares',
                                    'Diluted NI Available to Com Stockholders']
            
            for label in diluted_shares_labels:
                if label in income_stmt.index:
                    # For share counts, take the most recent quarter (not sum)
                    diluted_shares = income_stmt.loc[label, income_quarters[0]]
                    break
        
        # Format the values (as integers without commas)
        if operating_cash_flow is not None:
            operating_cash_flow = f"{int(operating_cash_flow)}"
        
        if free_cash_flow is not None:
            free_cash_flow = f"{int(free_cash_flow)}"
        
        if net_income is not None:
            net_income = f"{int(net_income)}"
        
        if basic_shares is not None:
            basic_shares = f"{int(basic_shares)}"
        
        if diluted_shares is not None:
            diluted_shares = f"{int(diluted_shares)}"
        
        return operating_cash_flow, free_cash_flow, net_income, basic_shares, diluted_shares
        
    except Exception as e:
        print(f"Error retrieving data for {symbol}: {e}", file=sys.stderr)
        return None, None, None, None, None


def read_symbols_from_file(filepath):
    """
    Read stock symbols from a file (one symbol per line).
    
    Args:
        filepath: Path to file containing stock symbols
        
    Returns:
        list: List of stock symbols
    """
    symbols = []
    try:
        with open(filepath, 'r') as f:
            for line in f:
                symbol = line.strip()
                # Skip empty lines and comments
                if symbol and not symbol.startswith('#'):
                    symbols.append(symbol.upper())
        return symbols
    except FileNotFoundError:
        print(f"Error: File '{filepath}' not found", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Error reading file '{filepath}': {e}", file=sys.stderr)
        sys.exit(1)


def main():
    parser = argparse.ArgumentParser(
        description='Get TTM Operating Cash Flow, Free Cash Flow, Net Income, and Share counts from Yahoo Finance using yfinance'
    )
    parser.add_argument('input', help='Stock ticker symbol (e.g., AAPL) or path to file containing list of symbols')
    parser.add_argument('-d', '--delay', type=float, default=0, 
                       help='Seconds to wait between fetching data for each symbol (default: 0)')
    
    args = parser.parse_args()
    
    # Determine if input is a file or a single symbol
    symbols = []
    if os.path.isfile(args.input):
        symbols = read_symbols_from_file(args.input)
        if not symbols:
            print("Error: No valid symbols found in file", file=sys.stderr)
            sys.exit(1)
    else:
        symbols = [args.input.upper()]
    
    # Print CSV header
    print("Symbol,Basic Average Shares,Diluted Average Shares,Net Income Common Stockholders (TTM),Operating Cash Flow (TTM),Free Cash Flow (TTM)")
    
    # Fetch data for each symbol
    for i, symbol in enumerate(symbols):
        operating_cf, free_cf, net_income, basic_shares, diluted_shares = get_cash_flow_yfinance(symbol)
        
        ocf_value = operating_cf if operating_cf else "N/A"
        fcf_value = free_cf if free_cf else "N/A"
        ni_value = net_income if net_income else "N/A"
        basic_value = basic_shares if basic_shares else "N/A"
        diluted_value = diluted_shares if diluted_shares else "N/A"
        
        print(f"{symbol},{basic_value},{diluted_value},{ni_value},{ocf_value},{fcf_value}")
        
        # Wait between requests if delay is specified and not the last symbol
        if args.delay > 0 and i < len(symbols) - 1:
            time.sleep(args.delay)


if __name__ == "__main__":
    main()
