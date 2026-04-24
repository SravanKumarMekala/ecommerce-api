from flask import Blueprint, request, jsonify
from database import orders_collection, products_collection, users_collection
from bson import ObjectId
from datetime import datetime

orders_bp = Blueprint("orders", __name__)

def serialize(doc):
    doc["_id"] = str(doc["_id"])
    return doc

@orders_bp.route("/", methods=["GET"])
def get_orders():
    orders = list(orders_collection.find())
    return jsonify([serialize(o) for o in orders]), 200

@orders_bp.route("/<order_id>", methods=["GET"])
def get_order(order_id):
    order = orders_collection.find_one({"_id": ObjectId(order_id)})
    if not order:
        return jsonify({"error": "Order not found"}), 404
    return jsonify(serialize(order)), 200

@orders_bp.route("/", methods=["POST"])
def create_order():
    data = request.get_json()
    if not data.get("user_id") or not data.get("products"):
        return jsonify({"error": "user_id and products are required"}), 400
    total = 0
    order_products = []
    for item in data["products"]:
        product = products_collection.find_one({"_id": ObjectId(item["product_id"])})
        if not product:
            return jsonify({"error": f"Product {item['product_id']} not found"}), 404
        quantity = item.get("quantity", 1)
        total += product["price"] * quantity
        order_products.append({
            "product_id": item["product_id"],
            "name": product["name"],
            "price": product["price"],
            "quantity": quantity
        })
    order = {
        "user_id": data["user_id"],
        "products": order_products,
        "total_amount": total,
        "status": "pending",
        "created_at": str(datetime.now())
    }
    result = orders_collection.insert_one(order)
    order["_id"] = str(result.inserted_id)
    return jsonify(order), 201

@orders_bp.route("/<order_id>/status", methods=["PUT"])
def update_order_status(order_id):
    data = request.get_json()
    order = orders_collection.find_one({"_id": ObjectId(order_id)})
    if not order:
        return jsonify({"error": "Order not found"}), 404
    orders_collection.update_one(
        {"_id": ObjectId(order_id)},
        {"$set": {"status": data.get("status", "pending")}}
    )
    updated = orders_collection.find_one({"_id": ObjectId(order_id)})
    return jsonify(serialize(updated)), 200