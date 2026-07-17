from flask import Flask, jsonify
from database import init_db

app = Flask(__name__)

# Create database tables
init_db()

@app.route("/")
def home():
    return jsonify({"message": "Task Manager API"})

@app.route("/health")
def health():
    return jsonify({"status": "Healthy"})

if __name__ == "__main__":
    app.run(debug=True)