from utils import get_stock_data, prepare_features
from model import train_and_predict

def get_recommendation(current, predicted):
    change = (predicted - current) / current * 100

    if change > 1:
        return f"📈 BUY (Expected +{change:.2f}%)"
    elif change < -1:
        return f"📉 SELL (Expected {change:.2f}%)"
    else:
        return f"🤝 HOLD (Expected {change:.2f}%)"

if __name__ == "__main__":
    ticker = input("Enter Stock Ticker (Example: AAPL, TSLA, MSFT): ").upper()

    data = get_stock_data(ticker)
    if data is None:
        print("❌ Invalid Ticker or No Data Found!")
        exit()

    X, y = prepare_features(data)

    predicted_price = train_and_predict(X, y).item()
    current_price = y[-1].item()

    print("\n--- RESULT ---")
    print(f"Current Price: {current_price:.2f}")
    print(f"Predicted Next Day Price: {predicted_price:.2f}")

    recommendation = get_recommendation(current_price, predicted_price)
    print("Recommendation:", recommendation)
