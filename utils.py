import requests
import pandas as pd

API_KEY = "GINF2QDCZQ1GLJPP"

def get_stock_data(symbol):
    url = f"https://www.alphavantage.co/query?function=TIME_SERIES_DAILY&symbol={symbol}&apikey={API_KEY}"
    response = requests.get(url).json()

    if "Time Series (Daily)" not in response:
        return None

    data = response["Time Series (Daily)"]
    df = pd.DataFrame(data).T
    df.index = pd.to_datetime(df.index)

    df.columns = ["Open", "High", "Low", "Close", "Volume"]
    df = df.astype(float)
    df = df.sort_index()
    return df

def compute_RSI(df, period=14):
    delta = df["Close"].diff()
    gain = (delta.where(delta > 0, 0)).rolling(period).mean()
    loss = (-delta.where(delta < 0, 0)).rolling(period).mean()
    RS = gain / loss
    df["RSI"] = 100 - (100 / (1 + RS))
    return df

def compute_MA(df):
    df["MA20"] = df["Close"].rolling(20).mean()
    df["MA50"] = df["Close"].rolling(50).mean()
    return df
