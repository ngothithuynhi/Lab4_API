from flask import Flask, request, jsonify
import json
import os

app = Flask(__name__)

DATA_DIR = "/app/data"
DATA_FILE = os.path.join(DATA_DIR, "orders.json")

# Đảm bảo thư mục tồn tại
os.makedirs(DATA_DIR, exist_ok=True)

def load_orders():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def save_orders(orders):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(orders, f, indent=2)

# Load dữ liệu cũ khi server khởi động
orders = load_orders()

@app.route("/orders", methods=["POST"])
def create_order():
    data = request.get_json()

    if not data or "product" not in data or "amount" not in data:
        return jsonify({"error": "Invalid Data"}), 400

    new_order = {
        "id": len(orders) + 1,
        "product": data["product"],
        "amount": data["amount"],
        "status": "CONFIRMED"
    }

    orders.append(new_order)
    save_orders(orders)

    print(f"Received Order: {new_order}")
    return jsonify(new_order), 201

@app.route("/orders", methods=["GET"])
def get_orders():
    return jsonify({
        "total": len(orders),
        "data": orders
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
