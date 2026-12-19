# Stock Portfolio Performance Tracker

A Python command-line tool that tracks a stock portfolio: enter tickers, buy prices and share counts, see total value and gain/loss % per holding, and automatically log a summary to CSV.

Stock Portfolio Performance Tracker is a lightweight Python 3 utility for monitoring your investments. You enter each position (ticker symbol, buy price, number of shares), and the program looks up the current price, then calculates invested capital, current market value, and the percentage gain or loss for each holding. Every run writes a transaction summary to `portfolio_summary.csv` using Python's built-in `csv` module, so you keep a simple history you can open in Excel or Google Sheets.

## Features

- Enter holdings as ticker, buy price and number of shares
- Looks up current prices from a sample CSV (live lookup planned)
- Calculates invested capital, current market value and gain/loss % per holding
- Shows portfolio totals and overall gain/loss
- Appends a timestamped summary to `portfolio_summary.csv` on every run
- Input validation and friendly handling of unknown tickers and file errors

## Requirements

- Python 3.8 or newer
- No third-party packages needed for the core version
- Optional (live prices): `yfinance` or `requests`

## Project Structure

```
Stock-Portfolio-Performance-Tracker/
├── portfolio.py            # main program
├── sample_prices.csv       # sample current prices (ticker, price)
├── portfolio_summary.csv   # generated on first run
├── README.md
├── .gitignore
└── tests/                  # optional unit tests
```

## Getting Started

1. Clone the repository:
   ```
   git clone https://github.com/<your-username>/Stock-Portfolio-Performance-Tracker.git
   cd Stock-Portfolio-Performance-Tracker
   ```
2. (Optional) For live prices, install the extra package:
   ```
   pip install yfinance
   ```
3. Run the program:
   ```
   python portfolio.py
   ```

## How to Use

1. Run the program.
2. For each holding, enter the ticker symbol, your buy price and the number of shares.
3. Finish entering holdings when prompted.
4. The program displays a summary table and saves it to `portfolio_summary.csv`.

## How the Numbers Are Calculated

| Metric | Formula |
|---|---|
| Invested capital | buy price × shares |
| Current market value | current price × shares |
| Gain/loss % | (current price − buy price) ÷ buy price × 100 |
| Portfolio total | sum of all holdings |

## Sample Output

```
Ticker  Shares  Buy Price  Current  Invested   Value     Gain/Loss
AAPL    10      150.00     180.00   1,500.00   1,800.00  +20.00%
TSLA    5       250.00     220.00   1,250.00   1,100.00  -12.00%
-----------------------------------------------------------------
TOTAL                               2,750.00   2,900.00  +5.45%
```

## CSV Log Format

Each run appends rows to `portfolio_summary.csv`:

| date | ticker | shares | buy_price | current_price | invested | current_value | gain_loss_pct |
|---|---|---|---|---|---|---|---|
| 2026-12-19 10:30 | AAPL | 10 | 150.00 | 180.00 | 1500.00 | 1800.00 | 20.00 |

## Sample Prices File

`sample_prices.csv` holds two columns, `ticker` and `price`. Add or edit rows to test with your own tickers.

## Roadmap

- [x] Core input, calculations and CSV logging
- [ ] Live price lookup with fallback to the sample CSV
- [ ] Load an existing portfolio from a file
- [ ] Sort by best/worst performer
- [ ] Add, edit and remove holdings from a menu
- [ ] Charts with `matplotlib`
- [ ] Unit tests and GitHub Actions workflow

## Limitations

- Prices from the sample CSV are static and may not reflect the market
- Does not account for fees, taxes or dividends
- For learning and tracking only, not financial advice

## Contributing

Suggestions and pull requests are welcome. Please open an issue first to discuss major changes.

## License

Released under the MIT License.
