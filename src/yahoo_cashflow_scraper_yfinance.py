#!/usr/bin/env python3
"""
Yahoo Finance Cash Flow Scraper (yfinance version)
Scrapes TTM Operating Cash Flow and Free Cash Flow for a given stock symbol.
Uses the yfinance library for reliable data access.
"""

import sys
import argparse
import yfinance as yf


def get_cash_flow_yfinance(symbol):
    """
    Get cash flow data using yfinance library.
    
    Args:
        symbol: Stock ticker symbol
        
    Returns:
        tuple: (operating_cash_flow, free_cash_flow) or (None, None) if not found
    """
    try:
        # Create ticker object
        ticker = yf.Ticker(symbol)
        
        # Get quarterly cash flow statement
        cash_flow = ticker.quarterly_cashflow
        
        if cash_flow is None or cash_flow.empty:
            print(f"No cash flow data available for {symbol}", file=sys.stderr)
            return None, None
        
        # Get the most recent 4 quarters (columns are sorted with most recent first)
        num_quarters = min(4, len(cash_flow.columns))
        if num_quarters < 4:
            print(f"Warning: Only {num_quarters} quarters of data available", file=sys.stderr)
        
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
        
        # Format the values (as integers without commas)
        if operating_cash_flow is not None:
            operating_cash_flow = f"{int(operating_cash_flow)}"
        
        if free_cash_flow is not None:
            free_cash_flow = f"{int(free_cash_flow)}"
        
        return operating_cash_flow, free_cash_flow
        
    except Exception as e:
        print(f"Error retrieving data: {e}", file=sys.stderr)
        return None, None


def main():
    parser = argparse.ArgumentParser(
        description='Get TTM Operating Cash Flow and Free Cash Flow from Yahoo Finance using yfinance'
    )
    parser.add_argument('symbol', help='Stock ticker symbol (e.g., AAPL, MSFT)')
    
    args = parser.parse_args()
    symbol = args.symbol.upper()
    
    # Get the data
    operating_cf, free_cf = get_cash_flow_yfinance(symbol)
    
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
