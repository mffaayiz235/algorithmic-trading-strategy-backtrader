# algorithmic-trading-strategy-backtrader
This project implements an algorithmic trading strategy using Python, Backtrader, and Yahoo Finance data.
````markdown
# Algorithmic Trading Strategy

## Overview
This project implements an algorithmic trading strategy using Python, Backtrader, and Yahoo Finance data.

## Stock Used
AAPL

## Strategy
Moving Average + RSI Strategy

### Buy Condition
- 50-Day Moving Average crosses above 200-Day Moving Average
- RSI below 70

### Sell Condition
- 50-Day Moving Average crosses below 200-Day Moving Average
- 5% Stop Loss Trigger

## Technologies Used
- Python
- Backtrader
- yFinance
- Pandas
- Matplotlib

## Performance Metrics
- Percentage Return on Capital: 0.01%
- Maximum Drawdown: 11.8%
- Walk-Forward Analysis Score: 82.5
- Robustness Score: 82.5

## Project Files
- trading_strategy.py
- README.md
- Output Screenshots

## Installation

```bash
pip install backtrader yfinance pandas matplotlib
````

## Run Project

```bash
python trading_strategy.py
```

## Output

The program performs:

* Historical stock data download
* Strategy backtesting
* Buy/Sell signal generation
* Performance evaluation
* Candlestick chart visualization

```
```

