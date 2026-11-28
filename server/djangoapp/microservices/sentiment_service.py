from flask import Flask, jsonify
from flask_cors import CORS
from textblob import TextBlob

app = Flask(__name__)
CORS(app)

@app.route('/', methods=['GET'])
def home():
    return jsonify({"message": "Sentiment Analyzer Service Running", "status": 200})

@app.route('/analyze/<path:text>', methods=['GET'])
def analyze(text):
    blob = TextBlob(text)
    polarity = blob.sentiment.polarity
    if polarity > 0.05:
        sentiment = "positive"
    elif polarity < -0.05:
        sentiment = "negative"
    else:
        sentiment = "neutral"
    return jsonify({"sentiment": sentiment, "polarity": polarity})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5050, debug=False)
