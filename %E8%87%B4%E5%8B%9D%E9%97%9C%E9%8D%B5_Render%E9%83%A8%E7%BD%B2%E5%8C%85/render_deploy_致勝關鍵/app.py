from pathlib import Path
from flask import Flask, send_file

app = Flask(__name__)
BASE_DIR = Path(__file__).resolve().parent

@app.route("/")
def home():
    return send_file(BASE_DIR / "index.html", mimetype="text/html")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
