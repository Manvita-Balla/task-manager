from flask import Flask, jsonify
from flask_jwt_extended import JWTManager

from database import init_db
from routes.register import register_bp
from routes.login import login_bp

import os
from dotenv import load_dotenv

from routes.tasks import tasks_bp


load_dotenv()

app = Flask(__name__)
app.config["JWT_SECRET_KEY"] = os.getenv("JWT_SECRET_KEY")
jwt = JWTManager(app)

init_db()

app.register_blueprint(register_bp)
app.register_blueprint(login_bp)
app.register_blueprint(tasks_bp)

@app.route("/")
def home():
    return jsonify({"message": "Task Manager API"})

@app.route("/health")
def health():
    return jsonify({"status": "Healthy"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)