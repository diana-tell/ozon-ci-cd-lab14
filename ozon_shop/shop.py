"""Ozon тақырыбындағы шағын оқу интернет-дүкені. Ozon сервисіне қатысы жоқ."""
from dataclasses import dataclass, field

PRODUCTS = {1: {"name": "Смартфон", "price": 200000}, 2: {"name": "Құлаққап", "price": 20000}, 3: {"name": "Ноутбук", "price": 350000}}


def product_search(term):
    return [dict(id=pid, **item) for pid, item in PRODUCTS.items() if term.casefold() in item["name"].casefold()]


def validate_email(email):
    return isinstance(email, str) and email.count("@") == 1 and "." in email.split("@")[-1]


def apply_coupon(total, code):
    if total < 0:
        raise ValueError("Сома теріс болмауы керек")
    if code == "SAVE10":
        return round(total * 0.9, 2)
    return total


def delivery_fee(total, city):
    if city.casefold() == "астана" and total >= 10000:
        return 0
    return 1500


@dataclass
class Shop:
    cart: dict = field(default_factory=dict)
    orders: list = field(default_factory=list)

    def catalog(self):
        return PRODUCTS.copy()

    def details(self, product_id):
        return PRODUCTS.get(product_id)

    def add_to_cart(self, product_id, quantity=1):
        if product_id not in PRODUCTS or quantity <= 0:
            raise ValueError("Тауар немесе саны қате")
        self.cart[product_id] = self.cart.get(product_id, 0) + quantity
        return self.cart[product_id]

    def remove_from_cart(self, product_id):
        return self.cart.pop(product_id, None)

    def subtotal(self):
        return sum(PRODUCTS[pid]["price"] * qty for pid, qty in self.cart.items())

    def checkout(self, email, city, coupon=""):
        if not validate_email(email):
            raise ValueError("Электрондық пошта қате")
        if not self.cart:
            raise ValueError("Себет бос")
        price = apply_coupon(self.subtotal(), coupon)
        total = price + delivery_fee(price, city)
        order = {"email": email, "city": city, "total": total, "items": self.cart.copy()}
        self.orders.append(order)
        self.cart.clear()
        return order

    def order_history(self):
        return self.orders.copy()
