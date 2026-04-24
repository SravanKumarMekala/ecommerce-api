from flask import Blueprint, request, jsonify
from database import users_collection
from bson import ObjectId
import hashlib

users_bp = Blueprint("users", __name__)

def serialize(doc):
    doc["_id"] = str(doc["_id"])
    return doc

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

@users_bp.route("/register", methods=["POST"])
def register():
    data = request.get_json()
    if not data.get("email") or not data.get("password"):
        return jsonify({"error": "Email and password are required"}), 400
    existing = users_collection.find_one({"email": data["email"]})
    if existing:
        return jsonify({"error": "User already exists"}), 400
    user = {
        "name": data.get("name", ""),
        "email": data["email"],
        "password": hash_password(data["password"]),
        "address": data.get("address", "")
    }
    result = users_collection.insert_one(user)
    user["_id"] = str(result.inserted_id)
    user.pop("password")
    return jsonify(user), 201

@users_bp.route("/login", methods=["POST"])
def login():
    data = request.get_json()
    user = users_collection.find_one({"email": data.get("email")})
    if not user or user["password"] != hash_password(data.get("password", "")):
        return jsonify({"error": "Invalid email or password"}), 401
    user["_id"] = str(user["_id"])
    user.pop("password")
    return jsonify({"message": "Login successful", "user": user}), 200

@users_bp.route("/", methods=["GET"])
def get_users():
    users = list(users_collection.find())
    for u in users:
        u["_id"] = str(u["_id"])
        u.pop("password", None)
    return jsonify(users), 200