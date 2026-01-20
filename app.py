import streamlit as st
import plotly.graph_objects as go
from utils import get_stock_data, compute_RSI, compute_MA
from model import predict_price

st.set_page_config(page_title="Stock Dashboard", layout="wide")

# ------------------- SIDEBAR -------------------
st.sidebar.title("⚙️ Controls")

market = st.sidebar.selectbox("Market", ["Global", "India", "Any"])

symbol = st.sidebar.text_input(
    "Enter Stock Symbol (e.g. AAPL, TSLA, RELIANCE.BSE, INFY.BSE)"
).upper()

search_btn = st.sidebar.button("🔍 Search")
predict_btn = st.sidebar.button("🤖 Generate Prediction")

# ------------------- VALIDATION -------------------
if not symbol:
    st.warning("Enter a stock symbol to begin...")
    st.stop()

# ------------------- BUTTON LOGIC -------------------
if search_btn:
    st.session_state['searched'] = True

if predict_btn:
    st.session_state['predicted'] = True

st.title("📈 Stock Trading Dashboard")

# ------------------- WAIT FOR SEARCH -------------------
if 'searched' not in st.session_state:
    st.info("Click **Search** to load stock data.")
    st.stop()

# ------------------- FETCH DATA -------------------
with st.spinner("Fetching Data..."):
    df = get_stock_data(symbol)

if df is None:
    st.error("❌ Invalid symbol or API limit reached!")
    st.stop()

df = compute_RSI(df)
df = compute_MA(df)

# ------------------- SHOW CHARTS -------------------
st.subheader("📊 Candlestick Chart")
fig = go.Figure(data=[go.Candlestick(
    x=df.index,
    open=df["Open"],
    high=df["High"],
    low=df["Low"],
    close=df["Close"]
)])
fig.update_layout(template="plotly_dark", height=400)
st.plotly_chart(fig, use_container_width=True)

st.subheader("📈 Moving Averages (MA20, MA50)")
ma_fig = go.Figure()
ma_fig.add_trace(go.Scatter(x=df.index, y=df["Close"], name="Close"))
ma_fig.add_trace(go.Scatter(x=df.index, y=df["MA20"], name="MA20"))
ma_fig.add_trace(go.Scatter(x=df.index, y=df["MA50"], name="MA50"))
ma_fig.update_layout(template="plotly_dark", height=350)
st.plotly_chart(ma_fig, use_container_width=True)

st.subheader("📉 RSI Indicator")
rsi_fig = go.Figure()
rsi_fig.add_trace(go.Scatter(x=df.index, y=df["RSI"], name="RSI"))
rsi_fig.update_layout(template="plotly_dark", height=300)
st.plotly_chart(rsi_fig, use_container_width=True)

# ------------------- WAIT FOR PREDICTION -------------------
if 'predicted' in st.session_state:
    current_price = df["Close"].iloc[-1]
    predicted_price = predict_price(df)
    change = ((predicted_price - current_price) / current_price) * 100

    st.subheader("🤖 Prediction Results")

    col1, col2, col3 = st.columns(3)
    col1.metric("Current Price", f"{current_price:.2f}")
    col2.metric("Predicted Price", f"{predicted_price:.2f}")
    col3.metric("Expected Change %", f"{change:.2f}%")

    st.subheader("🧾 Recommendation:")
    if change > 1:
        st.write("📈 **BUY** — bullish signal detected")
        st.write(f"Reason: Expected rise of +{change:.2f}%")
    elif change < -1:
        st.write("📉 **SELL** — bearish signal detected")
        st.write(f"Reason: Expected drop of {change:.2f}%")
    else:
        st.write("🤝 **HOLD** — sideways movement")
        st.write(f"Reason: Small expected change ({change:.2f}%)")
else:
    st.info("Click **Generate Prediction** to show AI analysis.")
