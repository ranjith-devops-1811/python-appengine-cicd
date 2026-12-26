from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({
        "message": "Welcome to Python CI/CD Pipeline!",
        "platform": "Google App Engine"
    })

@app.route("/health")
def health():
    return jsonify({
        "status": "UP"
    })