"""
Vehicle Service API - a simple Flask implementation.

Implements the CRUD endpoints defined in the Vehicle Service Collection / OpenAPI spec:
    POST   /vehicles        - Create a vehicle
    GET    /vehicles        - Get all vehicles
    GET    /vehicles/<id>   - Retrieve a vehicle
    PATCH  /vehicles/<id>   - Update a vehicle
    DELETE /vehicles/<id>   - Delete a vehicle

Auth: an API key passed via the "X-API-Key" header (matches the collection's auth).
Storage: in-memory dict, kept simple on purpose.
"""

import os
from flask import Flask, jsonify, request

app = Flask(__name__)

# API key expected in the X-API-Key header. Override via the API_KEY env var.
API_KEY = os.environ.get("API_KEY", "dev-secret-key")

# Required attribute when creating a vehicle (per the spec's 400 example).
REQUIRED_FIELDS = ["vin"]
# Fields a client is allowed to set / update.
ALLOWED_FIELDS = ["nickName", "vin", "make", "model", "year", "miles"]

# In-memory store: id -> vehicle dict.
vehicles = {}
next_id = 1


def require_api_key():
    """Return an error response tuple if the API key is missing/invalid, else None."""
    if request.headers.get("X-API-Key") != API_KEY:
        return jsonify({"message": "Unauthorized: invalid or missing X-API-Key."}), 401
    return None


@app.route("/vehicles", methods=["POST"])
def create_vehicle():
    auth_error = require_api_key()
    if auth_error:
        return auth_error

    data = request.get_json(silent=True) or {}

    # 400 - missing required attribute
    for field in REQUIRED_FIELDS:
        if field not in data or data[field] in (None, ""):
            return jsonify({"message": f"Request body missing required attribute: {field}"}), 400

    # 409 - vehicle already exists (same VIN)
    for existing in vehicles.values():
        if existing.get("vin") == data["vin"]:
            return (
                jsonify(
                    {
                        "message": (
                            f"Vehicle with VIN {data['vin']} already exists. "
                            f"Existing vehicle ID: {existing['id']}"
                        )
                    }
                ),
                409,
            )

    global next_id
    vehicle = {"id": next_id}
    for field in ALLOWED_FIELDS:
        if field in data:
            vehicle[field] = data[field]
    vehicles[next_id] = vehicle
    next_id += 1

    return jsonify(vehicle), 201


@app.route("/vehicles", methods=["GET"])
def get_all_vehicles():
    auth_error = require_api_key()
    if auth_error:
        return auth_error
    return jsonify(list(vehicles.values())), 200


@app.route("/vehicles/<int:vehicle_id>", methods=["GET"])
def get_vehicle(vehicle_id):
    auth_error = require_api_key()
    if auth_error:
        return auth_error

    vehicle = vehicles.get(vehicle_id)
    if vehicle is None:
        return jsonify({"message": f"Vehicle with id: {vehicle_id} not found."}), 404
    return jsonify(vehicle), 200


@app.route("/vehicles/<int:vehicle_id>", methods=["PATCH"])
def update_vehicle(vehicle_id):
    auth_error = require_api_key()
    if auth_error:
        return auth_error

    vehicle = vehicles.get(vehicle_id)
    if vehicle is None:
        return jsonify({"message": f"Vehicle with id: {vehicle_id} not found."}), 404

    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify({"message": "Bad request body."}), 400

    for field in ALLOWED_FIELDS:
        if field in data:
            vehicle[field] = data[field]

    return jsonify(vehicle), 200


@app.route("/vehicles/<int:vehicle_id>", methods=["DELETE"])
def delete_vehicle(vehicle_id):
    auth_error = require_api_key()
    if auth_error:
        return auth_error

    vehicles.pop(vehicle_id, None)
    # 204 - success (no body), idempotent delete
    return "", 204


@app.errorhandler(500)
def handle_500(_error):
    return jsonify({"message": "An unexpected error occurred."}), 500


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)
