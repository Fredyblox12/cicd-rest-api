from flask import Flask, jsonify, request

app = Flask(__name__)

# Simule une base de données en mémoire
users = [
    {"id": 1, "name": "Alice", "email": "alice@example.com"},
    {"id": 2, "name": "Bob", "email": "bob@example.com"},
]


@app.route("/health", methods=["GET"])
def health():
    """Health check endpoint — utilisé par Kubernetes et le pipeline."""
    return jsonify({"status": "ok"}), 200


@app.route("/users", methods=["GET"])
def get_users():
    """Retourne la liste de tous les utilisateurs."""
    return jsonify({"users": users}), 200


@app.route("/users/<int:user_id>", methods=["GET"])
def get_user(user_id):
    """Retourne un utilisateur par son ID."""
    user = next((u for u in users if u["id"] == user_id), None)
    if user is None:
        return jsonify({"error": "User not found"}), 404
    return jsonify(user), 200


@app.route("/users", methods=["POST"])
def create_user():
    """Crée un nouvel utilisateur."""
    data = request.get_json()
    if not data or "name" not in data or "email" not in data:
        return jsonify({"error": "name and email are required"}), 400
    new_user = {
        "id": len(users) + 1,
        "name": data["name"],
        "email": data["email"],
    }
    users.append(new_user)
    return jsonify(new_user), 201


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
