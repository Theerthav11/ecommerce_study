from django.shortcuts import render

# Create your views here.
def home(request):
    products = [
        {"name": "Wireless Headphones", "price": "$59.99", "image": "images/headphones.jpg"},
        {"name": "Smartwatch", "price": "$129.99", "image": "images/watch.jpg"},
        {"name": "Gaming Mouse", "price": "$39.99", "image": "images/mouse.jpg"},
        {"name": "Bluetooth Speaker", "price": "$79.99", "image": "images/speaker.jpg"},
    ]
    return render(request, 'home.html', {"products": products})

def shop(request):
    all_products = [
        {"name": "Wireless Headphones", "price": "$59.99", "image": "images/headphones.jpg"},
        {"name": "Smartwatch", "price": "$129.99", "image": "images/watch.jpg"},
        {"name": "Gaming Mouse", "price": "$39.99", "image": "images/mouse.jpg"},
        {"name": "Bluetooth Speaker", "price": "$79.99", "image": "images/speaker.jpg"},
        {"name": "Laptop Bag", "price": "$45.00", "image": "images/bag.jpg"},
        {"name": "Wireless Keyboard", "price": "$49.99", "image": "images/keyboard.jpg"},
        {"name": "LED Monitor", "price": "$199.99", "image": "images/monitor.jpg"},
        {"name": "Power Bank", "price": "$25.99", "image": "images/powerbank.jpg"},
    ]
    return render(request, "shop.html", {"products": all_products})

def cart(request):
    cart_items = [
        {"name": "Wireless Headphones", "price": 59.99, "qty": 2, "image": "images/headphones.jpg"},
        {"name": "Smartwatch", "price": 129.99, "qty": 1, "image": "images/watch.jpg"},
    ]

    # add item total
    for item in cart_items:
        item["item_total"] = item["price"] * item["qty"]

    total = sum(item["item_total"] for item in cart_items)

    return render(request, "cart.html", {"cart_items": cart_items, "total": total})

def checkout(request):
    # Usually you’d fetch cart data from session/db, for now mock:
    cart_items = [
        {"name": "Wireless Headphones", "price": 59.99, "qty": 1, "image": "images/headphones.jpg"},
        {"name": "Gaming Mouse", "price": 39.99, "qty": 2, "image": "images/mouse.jpg"},
    ]
    total = sum(item["price"] * item["qty"] for item in cart_items)

    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        phone = request.POST.get("phone")
        address = request.POST.get("address")
        payment = request.POST.get("payment")
        # Later you can save this to DB and process payment

        return render(request, "order_success.html", {
            "name": name,
            "total": total,
            "payment": payment
        })

    return render(request, "checkout.html", {"cart_items": cart_items, "total": total})
