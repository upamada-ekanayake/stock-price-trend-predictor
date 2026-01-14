import yfinance as yf
import pandas as pd
from datetime import datetime
import os


def fetch_stock_data(
    ticker: str,
    start_date: str,
    end_date: str,
    save_path: str = "data/raw"
):
    """
    Fetch historical stock data from Yahoo Finance.

    Parameters:
        ticker (str): Stock symbol (e.g., 'AAPL', 'MSFT')
        start_date (str): Start date in 'YYYY-MM-DD'
        end_date (str): End date in 'YYYY-MM-DD'
        save_path (str): Directory to save CSV file

    Returns:
        pd.DataFrame: Stock price data
    """

    # Create directory if it doesn't exist
    os.makedirs(save_path, exist_ok=True)

    print(f"Fetching data for {ticker} from {start_date} to {end_date}...")

    df = yf.download(
        ticker,
        start=start_date,
        end=end_date,
        progress=False
    )

    if df.empty:
        raise ValueError("No data fetched. Check ticker or date range.")

    df.reset_index(inplace=True)

    file_name = f"{ticker}_{start_date}_{end_date}.csv"
    file_path = os.path.join(save_path, file_name)

    df.to_csv(file_path, index=False)

    print(f"Data saved to {file_path}")

    return df


if __name__ == "__main__":
    fetch_stock_data(
        ticker="AAPL",
        start_date="2015-01-01",
        end_date=datetime.today().strftime("%Y-%m-%d")
    )