# Task 1:
from fastapi import FastAPI, Query
from typing import Optional

app = FastAPI()

products = [
    {"id": 1, "name": "Laptop", "price": 999, "category": "Electronics", "in_stock": True},
    {"id": 2, "name": "Mouse", "price": 25, "category": "Electronics", "in_stock": True},
    {"id": 3, "name": "Monitor", "price": 150, "category": "Electronics", "in_stock": False},
    {"id": 4, "name": "Desk", "price": 200, "category": "Furniture", "in_stock": True},
    {"id": 5, "name": "Laptop Stand", "price": 45, "category": "Accessories", "in_stock": True},
    {"id": 6, "name": "Mechanical Keyboard", "price": 120, "category": "Electronics", "in_stock": True},
    {"id": 7, "name": "Webcam", "price": 80, "category": "Electronics", "in_stock": True}
]

# --- EXISTING ENDPOINTS ---
@app.get("/products")
def get_products():
    return {"products": products, "total": len(products)}

@app.get("/products/category/{category_name}")
def get_products_by_category(category_name: str):
    filtered = [p for p in products if p["category"].lower() == category_name.lower()]
    return {"category": category_name, "products": filtered} if filtered else {"error": "No products found"}

@app.get("/products/instock")
def get_instock_products():
    instock_list = [p for p in products if p["in_stock"]]
    return {"in_stock_products": instock_list, "count": len(instock_list)}

@app.get("/store/summary")
def get_store_summary():
    total = len(products)
    in_stock = len([p for p in products if p["in_stock"]])
    categories = list(set([p["category"] for p in products]))
    return {"total_products": total, "in_stock": in_stock, "out_of_stock": total - in_stock, "categories": categories}

@app.get("/products/search/{keyword}")
def search_products(keyword: str):
    results = [p for p in products if keyword.lower() in p["name"].lower()]
    return {"results": results, "total_found": len(results)} if results else {"message": "No products matched"}

# --- NEW TASK: QUERY PARAMETER FILTER ---
@app.get("/products/filter")
def filter_products(
    min_price: Optional[int] = 0, 
    max_price: Optional[int] = 10000, 
    category: Optional[str] = None
):
    filtered_results = products
    
    # Filter by minimum price
    filtered_results = [p for p in filtered_results if p["price"] >= min_price]
    
    # Filter by maximum price (for the test URL in your image)
    filtered_results = [p for p in filtered_results if p["price"] <= max_price]
    
    # Filter by category if provided
    if category:
        filtered_results = [p for p in filtered_results if p["category"].lower() == category.lower()]
        
    return {"filters": {"min_price": min_price, "max_price": max_price, "category": category}, "products": filtered_results, "count": len(filtered_results)}

# Task 2:
# --- NEW TASK: GET ONLY PRICE ---
@app.get("/products/{product_id}/price")
def get_product_price(product_id: int):
    # Find the product by ID
    product = next((p for p in products if p["id"] == product_id), None)
    
    # If not found, return the required error
    if not product:
        return {"error": "Product not found"}
    
    # Return only the name and price
    return {
        "name": product["name"],
        "price": product["price"]
    }

# Task 3:
from fastapi import FastAPI, Query
from pydantic import BaseModel, Field
from typing import Optional, List

app = FastAPI()

# Data Lists
products = [
    {"id": 1, "name": "Laptop", "price": 999, "category": "Electronics", "in_stock": True},
    {"id": 2, "name": "Mouse", "price": 25, "category": "Electronics", "in_stock": True},
    {"id": 3, "name": "Monitor", "price": 150, "category": "Electronics", "in_stock": False},
    {"id": 4, "name": "Desk", "price": 200, "category": "Furniture", "in_stock": True},
    {"id": 5, "name": "Laptop Stand", "price": 45, "category": "Accessories", "in_stock": True},
    {"id": 6, "name": "Mechanical Keyboard", "price": 120, "category": "Electronics", "in_stock": True},
    {"id": 7, "name": "Webcam", "price": 80, "category": "Electronics", "in_stock": True}
]

# Task 3 List for Feedback
feedback_list = []

# --- PYDANTIC MODEL FOR TASK 3 ---
class CustomerFeedback(BaseModel):
    customer_name: str = Field(..., min_length=2)
    product_id: int = Field(..., gt=0)
    rating: int = Field(..., ge=1, le=5)
    comment: Optional[str] = Field(None, max_length=300)

# --- ALL PREVIOUS ENDPOINTS (GET) ---
@app.get("/products")
def get_products():
    return {"products": products, "total": len(products)}

@app.get("/products/category/{category_name}")
def get_products_by_category(category_name: str):
    filtered = [p for p in products if p["category"].lower() == category_name.lower()]
    return {"category": category_name, "products": filtered} if filtered else {"error": "No products found"}

@app.get("/products/instock")
def get_instock_products():
    instock_list = [p for p in products if p["in_stock"]]
    return {"in_stock_products": instock_list, "count": len(instock_list)}

@app.get("/store/summary")
def get_store_summary():
    total = len(products)
    in_stock = len([p for p in products if p["in_stock"]])
    categories = list(set([p["category"] for p in products]))
    return {"total_products": total, "in_stock": in_stock, "out_of_stock": total - in_stock, "categories": categories}

@app.get("/products/search/{keyword}")
def search_products(keyword: str):
    results = [p for p in products if keyword.lower() in p["name"].lower()]
    return {"results": results, "total_found": len(results)} if results else {"message": "No products matched"}

@app.get("/products/filter")
def filter_products(min_price: Optional[int] = 0, max_price: Optional[int] = 10000, category: Optional[str] = None):
    res = [p for p in products if p["price"] >= min_price and p["price"] <= max_price]
    if category: res = [p for p in res if p["category"].lower() == category.lower()]
    return {"products": res, "count": len(res)}

@app.get("/products/{product_id}/price")
def get_product_price(product_id: int):
    product = next((p for p in products if p["id"] == product_id), None)
    return {"name": product["name"], "price": product["price"]} if product else {"error": "Product not found"}

# --- NEW TASK 3: POST FEEDBACK ---
@app.post("/feedback")
def accept_feedback(feedback: CustomerFeedback):
    # Add to our list
    feedback_list.append(feedback.dict())
    
    return {
        "message": "Feedback submitted successfully",
        "feedback": feedback,
        "total_feedback": len(feedback_list)
    }

# Task 4:
from fastapi import FastAPI, Query
from typing import Optional

app = FastAPI()

products = [
    {"id": 1, "name": "Laptop", "price": 999, "category": "Electronics", "in_stock": True},
    {"id": 2, "name": "Mouse", "price": 25, "category": "Electronics", "in_stock": True},
    {"id": 3, "name": "Monitor", "price": 150, "category": "Electronics", "in_stock": False},
    {"id": 4, "name": "Desk", "price": 200, "category": "Furniture", "in_stock": True},
    {"id": 5, "name": "Laptop Stand", "price": 45, "category": "Accessories", "in_stock": True},
    {"id": 6, "name": "Mechanical Keyboard", "price": 120, "category": "Electronics", "in_stock": True},
    {"id": 7, "name": "Webcam", "price": 80, "category": "Electronics", "in_stock": True}
]

# --- PREVIOUS TASK ENDPOINTS (KEEPS EVERYTHING WORKING) ---
@app.get("/products")
def get_products():
    return {"products": products, "total": len(products)}

@app.get("/products/category/{category_name}")
def get_products_by_category(category_name: str):
    filtered = [p for p in products if p["category"].lower() == category_name.lower()]
    return {"category": category_name, "products": filtered} if filtered else {"error": "No products found"}

@app.get("/products/instock")
def get_instock_products():
    instock_list = [p for p in products if p["in_stock"]]
    return {"in_stock_products": instock_list, "count": len(instock_list)}

@app.get("/products/search/{keyword}")
def search_products(keyword: str):
    results = [p for p in products if keyword.lower() in p["name"].lower()]
    return {"results": results, "total_found": len(results)} if results else {"message": "No products matched"}

@app.get("/products/filter")
def filter_products(min_price: int = 0, max_price: int = 10000):
    filtered = [p for p in products if min_price <= p["price"] <= max_price]
    return {"products": filtered, "count": len(filtered)}

@app.get("/products/{product_id}/price")
def get_product_price(product_id: int):
    product = next((p for p in products if p["id"] == product_id), None)
    return {"name": product["name"], "price": product["price"]} if product else {"error": "Not found"}

# --- FINAL TASK: PRODUCT SUMMARY DASHBOARD ---
@app.get("/products/summary")
def get_product_summary():
    total_products = len(products)
    in_stock_count = len([p for p in products if p["in_stock"]])
    out_of_stock_count = total_products - in_stock_count
    
    # Calculating cheapest and most expensive (only name and price)
    raw_most_expensive = max(products, key=lambda x: x["price"])
    raw_cheapest = min(products, key=lambda x: x["price"])
    
    unique_categories = list(set([p["category"] for p in products]))
    
    return {
        "total_products": total_products,
        "in_stock_count": in_stock_count,
        "out_of_stock_count": out_of_stock_count,
        "most_expensive": {"name": raw_most_expensive["name"], "price": raw_most_expensive["price"]},
        "cheapest": {"name": raw_cheapest["name"], "price": raw_cheapest["price"]},
        "categories": unique_categories
    }

# Task 5:
from fastapi import FastAPI, Query
from typing import Optional

app = FastAPI()

# The complete product list (7 items)
products = [
    {"id": 1, "name": "Laptop", "price": 999, "category": "Electronics", "in_stock": True},
    {"id": 2, "name": "Mouse", "price": 25, "category": "Electronics", "in_stock": True},
    {"id": 3, "name": "Monitor", "price": 150, "category": "Electronics", "in_stock": False},
    {"id": 4, "name": "Desk", "price": 200, "category": "Furniture", "in_stock": True},
    {"id": 5, "name": "Laptop Stand", "price": 45, "category": "Accessories", "in_stock": True},
    {"id": 6, "name": "Mechanical Keyboard", "price": 120, "category": "Electronics", "in_stock": True},
    {"id": 7, "name": "Webcam", "price": 80, "category": "Electronics", "in_stock": True}
]

# 1. Get All Products
@app.get("/products")
def get_products():
    return {"products": products, "total": len(products)}

# 2. Filter by Category (Path Parameter)
@app.get("/products/category/{category_name}")
def get_products_by_category(category_name: str):
    filtered = [p for p in products if p["category"].lower() == category_name.lower()]
    if not filtered:
        return {"error": "No products found in this category"}
    return {"category": category_name, "products": filtered}

# 3. Get Only In-Stock Products
@app.get("/products/instock")
def get_instock_products():
    instock_list = [p for p in products if p["in_stock"]]
    return {"in_stock_products": instock_list, "count": len(instock_list)}

# 4. Search Products by Name (Keyword Search)
@app.get("/products/search/{keyword}")
def search_products(keyword: str):
    results = [p for p in products if keyword.lower() in p["name"].lower()]
    if not results:
        return {"message": "No products matched your search"}
    return {"results": results, "total_found": len(results)}

# 5. Filter by Minimum and Maximum Price (Query Parameters)
@app.get("/products/filter")
def filter_products(min_price: Optional[int] = 0, max_price: Optional[int] = 10000):
    filtered = [p for p in products if min_price <= p["price"] <= max_price]
    return {"filters": {"min": min_price, "max": max_price}, "products": filtered, "count": len(filtered)}

# 6. Get Lightweight Price Data (Specific Fields)
@app.get("/products/{product_id}/price")
def get_product_price(product_id: int):
    product = next((p for p in products if p["id"] == product_id), None)
    if not product:
        return {"error": "Product not found"}
    return {"name": product["name"], "price": product["price"]}

# 7. Product Summary Dashboard (Combined Logic)
@app.get("/products/summary")
def get_product_summary():
    total_products = len(products)
    in_stock_count = len([p for p in products if p["in_stock"]])
    
    # Logic for expensive/cheapest
    raw_most_expensive = max(products, key=lambda x: x["price"])
    raw_cheapest = min(products, key=lambda x: x["price"])
    
    unique_categories = list(set([p["category"] for p in products]))
    
    return {
        "total_products": total_products,
        "in_stock_count": in_stock_count,
        "out_of_stock_count": total_products - in_stock_count,
        "most_expensive": {"name": raw_most_expensive["name"], "price": raw_most_expensive["price"]},
        "cheapest": {"name": raw_cheapest["name"], "price": raw_cheapest["price"]},
        "categories": unique_categories
    }

# 8. Store Summary (Simplified Version)
@app.get("/store/summary")
def get_store_summary():
    return {
        "store_name": "My E-commerce Store",
        "total_products": len(products),
        "categories": list(set([p["category"] for p in products]))
    }

# Bonus:
from fastapi import FastAPI, Query
from typing import Optional, List
from pydantic import BaseModel

app = FastAPI()

# --- DATA STORAGE ---
products = [
    {"id": 1, "name": "Laptop", "price": 999, "category": "Electronics", "in_stock": True},
    {"id": 2, "name": "Mouse", "price": 25, "category": "Electronics", "in_stock": True},
    {"id": 3, "name": "Monitor", "price": 150, "category": "Electronics", "in_stock": False},
    {"id": 4, "name": "Desk", "price": 200, "category": "Furniture", "in_stock": True},
    {"id": 5, "name": "Laptop Stand", "price": 45, "category": "Accessories", "in_stock": True},
    {"id": 6, "name": "Mechanical Keyboard", "price": 120, "category": "Electronics", "in_stock": True},
    {"id": 7, "name": "Webcam", "price": 80, "category": "Electronics", "in_stock": True}
]

# Temporary list to store orders for the Bonus Task
orders = []

# Pydantic model for creating an order
class OrderCreate(BaseModel):
    product_id: int
    quantity: int

# --- PRODUCT ENDPOINTS (ALL PREVIOUS TASKS) ---
@app.get("/products")
def get_products():
    return {"products": products, "total": len(products)}

@app.get("/products/category/{category_name}")
def get_products_by_category(category_name: str):
    filtered = [p for p in products if p["category"].lower() == category_name.lower()]
    return {"category": category_name, "products": filtered} if filtered else {"error": "No products found"}

@app.get("/products/instock")
def get_instock_products():
    instock = [p for p in products if p["in_stock"]]
    return {"in_stock_products": instock, "count": len(instock)}

@app.get("/products/search/{keyword}")
def search_products(keyword: str):
    results = [p for p in products if keyword.lower() in p["name"].lower()]
    return {"results": results, "total_found": len(results)} if results else {"message": "No matches"}

@app.get("/products/filter")
def filter_products(min_price: int = 0, max_price: int = 10000):
    filtered = [p for p in products if min_price <= p["price"] <= max_price]
    return {"products": filtered, "count": len(filtered)}

@app.get("/products/summary")
def get_product_summary():
    raw_max = max(products, key=lambda x: x["price"])
    raw_min = min(products, key=lambda x: x["price"])
    return {
        "total_products": len(products),
        "most_expensive": {"name": raw_max["name"], "price": raw_max["price"]},
        "cheapest": {"name": raw_min["name"], "price": raw_min["price"]},
        "categories": list(set([p["category"] for p in products]))
    }

# --- BONUS TASK: ORDER TRACKER ---

@app.post("/orders")
def create_order(order_data: OrderCreate):
    new_id = len(orders) + 1
    new_order = {
        "order_id": new_id,
        "product_id": order_data.product_id,
        "quantity": order_data.quantity,
        "status": "pending"  # Requirement: Start as pending
    }
    orders.append(new_order)
    return new_order

@app.get("/orders/{order_id}")
def get_order(order_id: int):
    order = next((o for o in orders if o["order_id"] == order_id), None)
    return order if order else {"error": "Order not found"}

@app.patch("/orders/{order_id}/confirm")
def confirm_order(order_id: int):
    order = next((o for o in orders if o["order_id"] == order_id), None)
    if not order:
        return {"error": "Order not found"}
    order["status"] = "confirmed" # Requirement: Update status
    return {"message": f"Order {order_id} has been confirmed", "order": order}