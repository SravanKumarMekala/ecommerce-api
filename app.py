from flask import Flask
from routes.products import products_bp
from routes.users import users_bp
from routes.orders import orders_bp

app = Flask(__name__)

app.register_blueprint(products_bp, url_prefix="/products")
app.register_blueprint(users_bp, url_prefix="/users")
app.register_blueprint(orders_bp, url_prefix="/orders")

@app.route("/")
def root():
    return {
        "message": "E-Commerce API is running!",
        "endpoints": {
            "products": "/products",
            "users": "/users/register, /users/login, /users",
            "orders": "/orders"
        }
    }

if __name__ == "__main__":
    app.run(debug=True)