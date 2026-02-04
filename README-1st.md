This code was generated with Claude Code; the work was performed on 2026-02-03 using the web interface to Claude code.

Initially I tried to build a screen scraper, but Yahoo bot detection (apparently) would just return 404s. Then I ask Claude how to work around that issue and it first built a version using Selenium but almost immediately decided to use the 'yfinance' package instead.

The 'yfinance' version worked and so I iterated with Claude to tweak it so that I'd get Trailing Twelve Month (TTM) financials by aggregating the most recent four quarters, and so that I could provide a list of stocks in a file.

You can see the conversation with Claude in the very rough and unformated transcript captured in the 'log.log' file.

There are still issue ... like it sometimes gets NaN errors or reports that there is 'No cash flow data available'. But it is suprisingly good for what it does.

I never tested teh Selenium version. I never tried to improve the original naive screen scrapper nor the Selenium version. I recommend sticking with the 'yahoo_cashflow_scraper_yfinance.py' if you want to try it out or use it as a starting point.
