from flask import Blueprint, request, jsonify
from database import products_collection
from bson import ObjectId

products_bp = Blueprint("products", __name__)

def serialize(doc):
    doc["_id"] = str(doc["_id"])
    return doc

@products_bp.route("/", methods=["GET"])
def get_products():
    products = list(products_collection.find())
    return jsonify([serialize(p) for p in products]), 200

@products_bp.route("/<product_id>", methods=["GET"])
def get_product(product_id):
    product = products_collection.find_one({"_id": ObjectId(product_id)})
    if not product:
        return jsonify({"error": "Product not found"}), 404
    return jsonify(serialize(product)), 200

@products_bp.route("/", methods=["POST"])
def create_product():
    data = request.get_json()
    if not data.get("name") or not data.get("price"):
        return jsonify({"error": "Name and price are required"}), 400
    product = {
        "name": data["name"],
        "description": data.get("description", ""),
        "price": data["price"],
        "category": data.get("category", "general"),
        "stock": data.get("stock", 0)
    }
    result = products_collection.insert_one(product)
    product["_id"] = str(result.inserted_id)
    return jsonify(product), 201

@products_bp.route("/<product_id>", methods=["PUT"])
def update_product(product_id):
    data = request.get_json()
    product = products_collection.find_one({"_id": ObjectId(product_id)})
    if not product:
        return jsonify({"error": "Product not found"}), 404
    products_collection.update_one(
        {"_id": ObjectId(product_id)},
        {"$set": data}
    )
    updated = products_collection.find_one({"_id": ObjectId(product_id)})
    return jsonify(serialize(updated)), 200

@products_bp.route("/<product_id>", methods=["DELETE"])
def delete_product(product_id):
    product = products_collection.find_one({"_id": ObjectId(product_id)})
    if not product:
        return jsonify({"error": "Product not found"}), 404
    products_collection.delete_one({"_id": ObjectId(product_id)})
    return jsonify({"message": "Product deleted successfully"}), 200