from flask import Flask, jsonify

app = Flask(__name__)


@app.get("/")
def home():
    return jsonify(message="Deployed by my pipeline")


@app.get("/health")
def health():
    return jsonify(status="ok")
