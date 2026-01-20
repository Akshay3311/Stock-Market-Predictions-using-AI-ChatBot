from sklearn.linear_model import LinearRegression
import numpy as np

def predict_price(df):
    df = df.reset_index()
    df["Prev_Close"] = df["Close"].shift(1)
    df.dropna(inplace=True)

    X = np.array(df["Prev_Close"]).reshape(-1, 1)
    y = np.array(df["Close"]).reshape(-1, 1)

    model = LinearRegression()
    model.fit(X, y)
    next_price = model.predict([[df["Close"].iloc[-1]]])[0][0]
    return next_price
