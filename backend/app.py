from flask import Flask, request, jsonify
from flask_cors import CORS
from pymongo import MongoClient
import yfinance as yf
import numpy as np
import os
from dotenv import load_dotenv
import google.genai as genai

# Load env
load_dotenv()

app = Flask(__name__)
CORS(app)

# MongoDB
client = MongoClient(os.getenv("MONGO_URI"))
db = client["ai_portfolio"]

# Gemini client
genai_client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

@app.route("/api/ticker/<symbol>/history")
def get_history(symbol):
    ticker = yf.Ticker(symbol)
    hist = ticker.history(period="6mo")["Close"].pct_change().dropna()
    return jsonify(hist.reset_index().to_dict(orient="records"))

@app.route("/api/recommend", methods=["POST"])
def recommend():
    tickers = request.json.get("tickers", ["AAPL", "MSFT"])
    scores, weights = {}, {}

    for t in tickers:
        hist = yf.Ticker(t).history(period="6mo")["Close"].pct_change().dropna()
        arr = np.array(hist)
        if arr.std() > 0:
            scores[t] = float(arr.mean() / arr.std())

    pos = {t: s for t, s in scores.items() if s > 0}
    total = sum(pos.values()) or 1.0
    weights = {t: s / total for t, s in pos.items()}

    # Call Gemini for explanation
    prompt = f"Explain why these tickers {weights} are selected in simple terms for an investment portfolio."
    explanation = genai_client.models.generate_content(
        model="gemini-1.5-flash", contents=prompt
    ).text

    result = {"weights": weights, "scores": scores, "explanation": explanation}
    db.recommendations.insert_one(result)
    return jsonify(result)

if __name__ == "__main__":
    app.run(debug=True)
