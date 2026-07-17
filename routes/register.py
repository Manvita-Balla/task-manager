from flask import Blueprint, request, jsonify
from werkzeug.security import generate_password_hash
from database import get_db_connection

register_bp = Blueprint("register", __name__)

@register_bp.route("/register", methods=["POST"])
def register():
    data = request.get_json()

    username = data.get("username")
    password = data.get("password")
    role = data.get("role", "User")   # Default role is User

    if not username or not password:
        return jsonify({"error": "Username and password are required"}), 400

    conn = get_db_connection()
    cursor = conn.cursor()

    # Check if username already exists
    cursor.execute(
        "SELECT * FROM Users WHERE username = ?",
        (username,)
    )

    existing_user = cursor.fetchone()

    if existing_user:
        conn.close()
        return jsonify({"error": "Username already exists"}), 409

    # Hash password
    hashed_password = generate_password_hash(password)

    # Insert user
    cursor.execute(
        """
        INSERT INTO Users (username, password, role)
        VALUES (?, ?, ?)
        """,
        (username, hashed_password, role)
    )

    conn.commit()
    conn.close()

    return jsonify({"message": "User registered successfully"}), 201