from flask import Flask, render_template, request, redirect, url_for, session, flash

app = Flask(__name__)
app.secret_key = "change-this-secret-key"

FOODS = [
    {"id": 1, "name": "Margherita Pizza", "price": 200,
     "image": "https://images.unsplash.com/photo-1574071318508-1cdbab80d002?w=400",
     "description": "Classic pizza with tomato, mozzarella and basil."},
    {"id": 2, "name": "Cheeseburger", "price": 700,
     "image": "https://images.unsplash.com/photo-1568901346375-23c9450c58cd?w=400",
     "description": "Juicy beef patty with cheddar and pickles."},
    {"id": 3, "name": "Sushi Platter", "price": 1000,
     "image": "https://png.pngtree.com/background/20230426/original/pngtree-platter-full-of-sushi-picture-image_2480796.jpg",
     "description": "Assorted nigiri and maki rolls."},
    {"id": 4, "name": "Caesar Salad", "price": 600,
     "image": "https://images.unsplash.com/photo-1546793665-c74683f339c1?w=400",
     "description": "Crisp romaine, parmesan, croutons, Caesar dressing."},
     {"id": 7, "name": "Karahi", "price": 800,
     "image": "https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?w=400",
     "description": "Spicy chicken karahi cooked in a traditional wok."},
     {"id": 5, "name": "Biryani", "price": 450,
     "image": "https://images.unsplash.com/photo-1563379091339-03b21ab4a4f8?w=400",
     "description": "Fragrant basmati rice with spiced chicken and herbs."},
    
    {"id": 9, "name": "White Karahi", "price": 900,
     "image": "https://images.unsplash.com/photo-1631292784640-2b24be784d5d?w=400",
     "description": "Creamy white chicken karahi with yogurt, cream and mild spices."},
     {"id": 10, "name": "Mango Juice", "price": 200,
     "image": "https://images.unsplash.com/photo-1546173159-315724a31696?w=400",
     "description": "Fresh chilled mango juice made from ripe mangoes."},
    {"id": 11, "name": "Cold Drink", "price": 400,
     "image": "https://images.unsplash.com/photo-1581636625402-29b2a704ef13?w=400",
     "description": "Refreshing chilled soft drink served with ice."},
    {"id": 12, "name": "Cake", "price": 900,
     "image": "https://images.unsplash.com/photo-1578985545062-69928b1d9587?w=400",
     "description": "Soft, moist cake with creamy frosting — perfect for any occasion."},
     {"id": 13, "name": "Donut", "price": 300,
     "image": "https://images.unsplash.com/photo-1551024601-bec78aea704b?w=400",
     "description": "Soft, glazed donut with a sweet sugary coating."},
    {"id": 14, "name": "Shami Kabab burger", "price": 800,
     "image": "https://images.unsplash.com/photo-1606755962773-d324e0a13086?w=400",
     "description": "spiced shami kababs burger with cheese"},
]
    


ORDERS = []


def get_food(food_id):
    return next((f for f in FOODS if f["id"] == food_id), None)


def get_cart():
    return session.setdefault("cart", {})


def cart_items_with_totals():
    cart = get_cart()
    items, total = [], 0.0
    for fid, qty in cart.items():
        food = get_food(int(fid))
        if not food:
            continue
        subtotal = food["price"] * qty
        total += subtotal
        items.append({**food, "quantity": qty, "subtotal": subtotal})
    return items, total


@app.route("/")
def index():
    return render_template("index.html", foods=FOODS)


@app.route("/add_to_cart/<int:food_id>")
def add_to_cart(food_id):
    if not get_food(food_id):
        flash("Item not found.")
        return redirect(url_for("index"))
    cart = get_cart()
    cart[str(food_id)] = cart.get(str(food_id), 0) +1
    session.modified = True
    flash("Added to cart.")
    return redirect(url_for("index"))


@app.route("/remove_from_cart/<int:food_id>")
def remove_from_cart(food_id):
    cart = get_cart()
    cart.pop(str(food_id), None)
    session.modified = True
    return redirect(url_for("cart"))


@app.route("/cart")
def cart():
    items, total = cart_items_with_totals()
    return render_template("cart.html", items=items, total=total)


@app.route("/checkout", methods=["GET", "POST"])
def checkout():
    items, total = cart_items_with_totals()
    if request.method == "POST":
        if not items:
            flash("Your cart is empty.")
            return redirect(url_for("index"))
        order = {
            "id": len(ORDERS) + 1,
            "name": request.form.get("name", "").strip(),
            "address": request.form.get("address", "").strip(),
            "phone": request.form.get("phone", "").strip(),
            "items": items,
            "total": total,
        }
        ORDERS.append(order)
        session["cart"] = {}
        return render_template("confirmation.html", order=order)
    return render_template("checkout.html", items=items, total=total)


@app.route("/orders")
def orders():
    return render_template("cart.html", items=[], total=0, orders=ORDERS)


if __name__ == "__main__":
    app.run(debug=True)
