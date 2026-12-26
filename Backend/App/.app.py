from pathlib import Path
from flask import Flask, render_template, jsonify

ROOT_DIR = Path(__file__).resolve().parents[2]

app = Flask(
    __name__,
    template_folder=str(ROOT_DIR / "Dashboard" / "templates"),
    static_folder=str(ROOT_DIR / "Dashboard" / "static")
)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/health")
def health():
    return jsonify({
        "status": "online",
        "project": "RouteNode AI"
    })

if __name__ == "__main__":
    app.run(debug=True)