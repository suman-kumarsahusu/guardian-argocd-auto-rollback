from flask import Flask
app = Flask(__name__)

@app.route("/")
def home():
    return "Guardian Demo - v1 - GOOD - Error 0%"

@app.route("/health")
def health():
    return "OK", 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)