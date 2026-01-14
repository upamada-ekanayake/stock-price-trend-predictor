# Phase 9 – Final System Write-Up

## Project Objective
The goal of this project is to predict short-term stock market direction using
machine learning while maintaining strict time-series discipline and avoiding
data leakage.

## Data Overview
- Assets: AAPL, SPY
- Timeframe: Daily data (2015–2026)
- Features: Momentum, trend, volatility, market structure
- Target: Binary direction of future 5-day return

## Modeling Approach
Tree-based models (Random Forest, Gradient Boosting) were selected due to their
ability to capture nonlinear market behavior and maintain interpretability.

## Validation Strategy
A strict train/validation/test split was applied in chronological order.
Hyperparameter tuning was performed using time-series cross-validation.

## Strategy Logic
Model predictions were filtered using a regime-detection layer to avoid trading
during non-trending market conditions.

## Final Results
- Strategy return: 30.65%
- Buy & hold return: 23.39%
- Sharpe ratio: 3.15
- Trades executed: 34

## Key Takeaways
The system demonstrates a structural trading edge that generalizes beyond the
training asset and remains robust under unseen data.