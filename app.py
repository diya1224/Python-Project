from flask import Flask, render_template, request, redirect, url_for
from pymongo import MongoClient

app = Flask(__name__)

# MongoDB Connection
client = MongoClient("mongodb://localhost:27017/")
db = client["ecommerce"]
products_collection = db["products"]
cart_collection = db["cart"]

# Home Page
@app.route("/")
def home():
    products = list(products_collection.find())
    return render_template("index.html", products=products)

@app.route("/products")
def products():
    all_products = list(products_collection.find())
    return render_template("products.html", products=all_products)

# Add Product
@app.route("/add", methods=["GET", "POST"])
def add_product():
    if request.method == "POST":
        name = request.form["name"]
        price = request.form["price"]
        image = request.form["image"]

        products_collection.insert_one({
            "name": name,
            "price": price,
            "image": image
        })
        return redirect(url_for("home"))

    return render_template("add_product.html")

# Add to Cart
@app.route("/add_to_cart/<id>")
def add_to_cart(id):
    product = products_collection.find_one({"_id": id})
    if product:
        cart_collection.insert_one(product)
    return redirect(url_for("cart"))
products = list(products_collection.find())

for p in products:
    print(p)

# Cart Page
@app.route("/cart")
def cart():
    items = list(cart_collection.find())
    total = sum(int(item["price"]) for item in items)
    return render_template("cart.html", items=items, total=total)

if __name__ == "__main__":
    app.run(debug=True)