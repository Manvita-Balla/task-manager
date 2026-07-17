from flask import Flask, jsonify
from database import init_db
from routes.register import register_bp

app = Flask(__name__)

# Create database tables
init_db()

app.register_blueprint(register_bp)

@app.route("/")
def home():
    return jsonify({"message": "Task Manager API"})

@app.route("/health")
def health():
    return jsonify({"status": "Healthy"})

if __name__ == "__main__":
    app.run(debug=True)