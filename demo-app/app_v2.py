from flask import Flask
app = Flask(__name__)

@app.route("/")
def home():
    return "Guardian Demo - v2 - BAD - Error 100%"

@app.route("/health")
def health():
    return "UNHEALTHY"

@app.route("/metrics")
def metrics():
    return "error_rate 100"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)