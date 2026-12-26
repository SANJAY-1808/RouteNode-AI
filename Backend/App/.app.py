from pathlib import Path
import sys

from flask import Flask, render_template, jsonify

ROOT_DIR = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT_DIR / "Backend"))

from Vehicle_detection.vehicle_detection import detect_vehicles
from Risk_Analysis.risk_analysis import analyze_risk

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


@app.route("/vehicles")
def vehicles():
    return jsonify(detect_vehicles())


@app.route("/risk")
def risk():
    vehicle_data = detect_vehicles()
    return jsonify(analyze_risk(vehicle_data))


if __name__ == "__main__":
    app.run(debug=True)