
from flask import Flask, jsonify, request

app = Flask(__name__)

users = {
    101: {
        "id": 101,
        "name": "Test User A",
        "email": "usera@example.test"
    },
    102: {
        "id": 102,
        "name": "Test User B",
        "email": "userb@example.test"
    }
}


@app.route("/api/user/<int:user_id>", methods=["GET"])
def get_user(user_id):

    logged_in_user = request.headers.get("X-User-ID")

    if logged_in_user is None:
        return jsonify({"error": "Authentication required"}), 401

    if not logged_in_user.isdigit():
        return jsonify({"error": "Invalid user identity"}), 400

    if int(logged_in_user) != user_id:
        return jsonify({"error": "Access denied"}), 403

    user = users.get(user_id)

    if user is None:
        return jsonify({"error": "User not found"}), 404

    return jsonify(user), 200


if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=False
    )
