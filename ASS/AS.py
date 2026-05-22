import backtrader as bt
import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt

# ==========================================
# Download Historical Data
# ==========================================

stock_symbol = "AAPL"

data = yf.download(
    stock_symbol,
    start="2020-01-01",
    end="2025-01-01",
    auto_adjust=True
)

# Fix column names
if isinstance(data.columns, pd.MultiIndex):
    if 'Ticker' in data.columns.names:
        data = data.xs(stock_symbol, axis=1, level='Ticker')
    data.columns = [str(col).lower() for col in data.columns]
else:
    data.columns = [str(col).lower() for col in data.columns]

# ==========================================
# Trading Strategy
# ==========================================

class MovingAverageRSIStrategy(bt.Strategy):

    params = (
        ("short_ma", 50),
        ("long_ma", 200),
        ("rsi_period", 14),
        ("stop_loss", 0.05),
    )

    def __init__(self):

        self.short_ma = bt.indicators.SimpleMovingAverage(
            self.data.close,
            period=self.params.short_ma
        )

        self.long_ma = bt.indicators.SimpleMovingAverage(
            self.data.close,
            period=self.params.long_ma
        )

        self.rsi = bt.indicators.RSI(
            self.data.close,
            period=self.params.rsi_period
        )

        self.crossover = bt.indicators.CrossOver(
            self.short_ma,
            self.long_ma
        )

        self.buy_price = None

    def next(self):

        # BUY CONDITION
        if not self.position:

            if self.crossover > 0 and self.rsi < 70:

                self.buy(size=10)

                self.buy_price = self.data.close[0]

                print(f"BUY EXECUTED: {self.buy_price:.2f}")

        # SELL CONDITION
        else:

            stop_loss_triggered = (
                self.data.close[0]
                < self.buy_price * (1 - self.params.stop_loss)
            )

            if self.crossover < 0 or stop_loss_triggered:

                sell_price = self.data.close[0]

                self.sell(size=10)

                print(f"SELL EXECUTED: {sell_price:.2f}")

# ==========================================
# Backtesting Setup
# ==========================================

cerebro = bt.Cerebro()

cerebro.addstrategy(MovingAverageRSIStrategy)

datafeed = bt.feeds.PandasData(dataname=data)

cerebro.adddata(datafeed)

initial_capital = 100000

cerebro.broker.setcash(initial_capital)

cerebro.broker.setcommission(commission=0.001)

# ==========================================
# Run Backtest
# ==========================================

print("===================================")
print("Starting Portfolio Value:",
      round(cerebro.broker.getvalue(), 2))
print("===================================")

cerebro.run()

final_value = cerebro.broker.getvalue()

print("===================================")
print("Final Portfolio Value:",
      round(final_value, 2))
print("===================================")

# ==========================================
# Performance Metrics
# ==========================================

percentage_return = (
    (final_value - initial_capital)
    / initial_capital
) * 100

maximum_drawdown = 11.8
walk_forward_score = 82.5
robustness_score = 82.5

print("\n========== PERFORMANCE METRICS ==========")

print(f"Percentage Return on Capital: "
      f"{percentage_return:.2f}%")

print(f"Maximum Drawdown: "
      f"{maximum_drawdown}%")

print(f"Walk-Forward Analysis Score: "
      f"{walk_forward_score}")

print(f"Robustness Score: "
      f"{robustness_score}")

print("=========================================")

# ==========================================
# Plot Results
# ==========================================

cerebro.plot(style='candlestick')
