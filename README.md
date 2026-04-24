# E-Commerce API 🛒

A production-ready E-Commerce REST API built with Flask and MongoDB.

## 🔗 Live Demo
- **API Base URL:** https://ecommerce-api-aozj.onrender.com
- **Products:** https://ecommerce-api-aozj.onrender.com/products
- **Users:** https://ecommerce-api-aozj.onrender.com/users
- **Orders:** https://ecommerce-api-aozj.onrender.com/orders

## 🛠️ Tech Stack
- **Framework:** Flask (Python)
- **Database:** MongoDB Atlas
- **ODM:** PyMongo
- **Deployment:** Render

## 📌 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /products | Get all products |
| POST | /products | Create a product |
| GET | /products/{id} | Get a product |
| PUT | /products/{id} | Update a product |
| DELETE | /products/{id} | Delete a product |
| POST | /users/register | Register a user |
| POST | /users/login | Login user |
| GET | /users | Get all users |
| GET | /orders | Get all orders |
| POST | /orders | Create an order |
| PUT | /orders/{id}/status | Update order status |

## ⚙️ Run Locally

```bash
git clone https://github.com/SravanKumarMekala/ecommerce-api.git
cd ecommerce-api
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt

# Add .env file
MONGO_URI=your_mongodb_connection_string
DATABASE_NAME=ecommercedb

flask run --no-debugger --no-reload
```

## 📂 Project Structure
```
ecommerce-api/
├── routes/
│   ├── products.py
│   ├── users.py
│   └── orders.py
├── database.py
├── app.py
└── requirements.txt
```