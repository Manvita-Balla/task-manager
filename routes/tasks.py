from flask import Blueprint, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity

tasks_bp = Blueprint("tasks", __name__)

@tasks_bp.route("/tasks", methods=["GET"])
@jwt_required()
def get_tasks():

    current_user = get_jwt_identity()

    return jsonify({
        "message": "Access granted",
        "user_id": current_user
    }), 200