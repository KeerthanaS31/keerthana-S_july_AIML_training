def add_item(item, cart=None):
    if cart is None:
        cart = []
    cart.append(item)
    return cart


def create_cart(owner, discount=0):
    return {
        "owner": owner,
        "items": [],
        "discount": discount
    }


def add_to_cart(cart, name, price, qty=1):
    cart["items"].append({
        "name": name,
        "price": price,
        "qty": qty
    })


def update_price(price_tuple, new_price):
    try:
        price_tuple[0] = new_price
    except TypeError:
        print("Tuples are immutable. Price cannot be changed.")


def calculate_total(cart):
    total = 0
    for item in cart["items"]:
        total += item["price"] * item["qty"]

    discount = total * cart["discount"] / 100
    return total - discount


cart1 = create_cart("Keerthana", 10)
cart2 = create_cart("Aarav", 5)

add_to_cart(cart1, "Book", 500, 2)
add_to_cart(cart1, "Pen", 20, 5)

add_to_cart(cart2, "Notebook", 100, 3)

print(cart1)
print(cart2)

print("Cart1 Total:", calculate_total(cart1))
print("Cart2 Total:", calculate_total(cart2))

update_price((100, 200), 150)

# Discussion Answers
# 1. discount=0 is immutable, cart=[] is mutable.
# 2. Rebinding creates a new object, mutating changes the existing object.
# 3. Mutable: list, dict, set. Immutable: tuple, str, int.
# 4. Changes to a list inside a function reflect outside because lists are mutable.
