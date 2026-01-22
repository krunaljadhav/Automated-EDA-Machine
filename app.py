from flask import Flask, render_template, request
from eda.eda_engine import run_eda
import matplotlib
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import os
matplotlib.use("Agg")



app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
PLOT_FOLDER = "static/plots"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(PLOT_FOLDER, exist_ok=True)

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        file = request.files["file"]
        filepath = os.path.join(UPLOAD_FOLDER, file.filename)
        file.save(filepath)

        results = run_eda(filepath)
        return render_template("dashboard.html", results=results)

    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)
