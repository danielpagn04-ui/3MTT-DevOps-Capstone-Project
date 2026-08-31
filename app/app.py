from flask import Flask, render_template, jsonify
import os

app = Flask(__name__)

@app.route("/")
def home():
    return render_template(
        "index.html",
        environment=os.getenv("ENVIRONMENT", "Production")
    )

@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "service": "3MTT DevOps Capstone Application"
    }), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
