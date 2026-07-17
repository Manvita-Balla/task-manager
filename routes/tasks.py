from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity, get_jwt

from database import get_db_connection

tasks_bp = Blueprint("tasks", __name__)

# GET ALL TASKS

@tasks_bp.route("/tasks", methods=["GET"])
@jwt_required()
def get_tasks():

    claims = get_jwt()
    role = claims["role"]

    user_id = get_jwt_identity()

    conn = get_db_connection()
    cursor = conn.cursor()

    if role == "Admin":
        cursor.execute("SELECT * FROM Tasks")
    else:
        cursor.execute(
            "SELECT * FROM Tasks WHERE user_id = ?",
            (user_id,)
        )

    tasks = [dict(row) for row in cursor.fetchall()]

    conn.close()

    return jsonify(tasks), 200


# CREATE TASK (ADMIN ONLY)

@tasks_bp.route("/tasks", methods=["POST"])
@jwt_required()
def create_task():

    claims = get_jwt()

    if claims["role"] != "Admin":
        return jsonify({"error": "Admin access required"}), 403

    data = request.get_json()

    title = data.get("title")
    status = data.get("status")
    user_id = data.get("user_id")

    if not title or not status or not user_id:
        return jsonify({"error": "title, status and user_id are required"}), 400

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO Tasks (title, status, user_id)
        VALUES (?, ?, ?)
        """,
        (title, status, user_id)
    )

    conn.commit()

    task_id = cursor.lastrowid

    conn.close()

    return jsonify({
        "message": "Task created successfully",
        "task_id": task_id
    }), 201

# UPDATE TASK (ADMIN ONLY)

@tasks_bp.route("/tasks/<int:id>", methods=["PUT"])
@jwt_required()
def update_task(id):

    claims = get_jwt()

    if claims["role"] != "Admin":
        return jsonify({"error": "Admin access required"}), 403

    data = request.get_json()

    title = data.get("title")
    status = data.get("status")

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM Tasks WHERE id=?",
        (id,)
    )

    task = cursor.fetchone()

    if task is None:
        conn.close()
        return jsonify({"error": "Task not found"}), 404

    cursor.execute(
        """
        UPDATE Tasks
        SET title=?, status=?
        WHERE id=?
        """,
        (title, status, id)
    )

    conn.commit()
    conn.close()

    return jsonify({
        "message": "Task updated successfully"
    }), 200


# DELETE TASK (ADMIN ONLY)

@tasks_bp.route("/tasks/<int:id>", methods=["DELETE"])
@jwt_required()
def delete_task(id):

    claims = get_jwt()

    if claims["role"] != "Admin":
        return jsonify({"error": "Admin access required"}), 403

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM Tasks WHERE id=?",
        (id,)
    )

    task = cursor.fetchone()

    if task is None:
        conn.close()
        return jsonify({"error": "Task not found"}), 404

    cursor.execute(
        "DELETE FROM Tasks WHERE id=?",
        (id,)
    )

    conn.commit()
    conn.close()

    return jsonify({
        "message": "Task deleted successfully"
    }), 200