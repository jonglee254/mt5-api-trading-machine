# FX-SCALPER-APP — MT5 Multi-Asset Quant Scalping Platform

A professional quantitative trading research, backtesting, and live/paper execution platform for **XAUUSD (Gold)**, **Major Forex pairs**, and **Deriv Synthetic Indices**, powered by the confluence model:
$$\text{9 EMA} + \text{Session VWAP} + \text{Volume (RVOL)} + \text{Volume Delta} + \text{Market Structure Key Levels}$$

---

## 🏛 System Architecture & 20 Engines

1. **MT5 Connection Engine** (`backend/core/mt5_connection.py`): Connects to MT5, auto-detects broker symbol aliases (`XAUUSD`, `GOLD`, `EURUSDm`, `Volatility 75`), reads leverage and contract specifications.
2. **Market Data Engine** (`backend/core/market_data.py`): Retrieves ticks, M1, M5, M15, and H1 data with strict chronological timestamp alignment and zero look-ahead bias.
3. **9 EMA Momentum Engine** (`backend/core/indicators.py`): Computes 9 EMA, multi-bar slope, rate of change, and flat market filter.
4. **Session VWAP Engine** (`backend/core/vwap_engine.py`): Anchored session VWAP (Daily, London, NY), standard deviation bands ($\pm 1\sigma, \pm 2\sigma$), and slope.
5. **Volume Engine** (`backend/core/volume_engine.py`): Volume SMA(20) and Relative Volume (RVOL) participation confirmation.
6. **Volume Delta Engine** (`backend/core/volume_delta.py`): Computes True Delta (when supported), labeled proxy delta for tick volume, Cumulative Delta (CVD), and Delta-Price divergence. Gracefully disabled for Deriv synthetics.
7. **Market Structure Engine** (`backend/core/market_structure.py`): Zero look-ahead pivot detection with lagged confirmation ($t + n_2$), swing classifications (HH/HL/LH/LL), Support/Resistance, and Break of Structure (BOS).
8. **Signal Scoring Engine** (`backend/core/signal_engine.py`): 0–10 configurable Buy/Sell scoring with auditable machine-readable explanations.
9. **Strategy Confluence Engine** (`backend/core/strategy_engine.py`): Trend $\to$ Pullback $\to$ EMA/VWAP interaction $\to$ Volume/Delta confirmation $\to$ Rejection price action.
10. **Risk Management Engine** (`backend/core/risk_manager.py`): Daily loss circuit breaker, max drawdown limits, consecutive loss cooldowns, and spread filters.
11. **Position Sizing Engine** (`backend/core/position_sizer.py`): Dynamic lot sizing based on account equity %, stop distance, and broker contract specs. Treats leverage as a margin constraint.
12. **Order Execution Engine** (`backend/core/order_execution.py`): MT5 deal routing, slippage control, and broker retcode handling.
13. **Trade Management Engine** (`backend/core/trade_manager.py`): Trailing stops (9 EMA / ATR), break-even at 1R, and partial exits.
14. **Quantitative Backtest Engine** (`backend/core/backtest_engine.py`): Next-bar open execution, spread/commission/slippage modeling, and full ablation testing matrix (Tests A through F).
15. **Performance Analytics Engine** (`backend/core/analytics_engine.py`): Profit factor, win rate, expectancy, Sharpe/Sortino ratios, holding times, and Monte Carlo simulation (1,000 resamples).
16. **Market Scanner Engine** (`backend/core/market_scanner.py`): Watchlist-wide real-time scanner ranking setups by score and signal strength.
17. **Structured Logger** (`backend/core/logger.py`): Auditable logs for signals, orders, risk blocks, and indicator states.
18. **FastAPI Backend** (`backend/app.py`): High-speed REST API endpoints for all platform capabilities.
19. **Paper Trading Engine** (`backend/core/paper_trader.py`): Virtual simulated execution with real-time tick evaluation.
20. **Vue 3 Frontend Dashboard** (`frontend/`): Dark glassmorphic interface with interactive candlestick charts, live scanner, signal inspector, position manager, and backtest lab.

---

## 🚀 1-Click Quick Start (All in One Terminal)

Simply run:
```bash
python run_platform.py
```
*(Or double click `start_platform.bat` on Windows)*

This will automatically:
1. Start the **Vue 3 Glassmorphic Dashboard** on `http://localhost:5173`.
2. Start the **FastAPI Backend & Autonomous Engine** on `http://localhost:8000`.
3. Open your browser directly to the trading terminal.
4. Auto-connect to MT5 with your saved credentials.

When you press `Ctrl+C` in that single terminal, both servers shut down cleanly together.

