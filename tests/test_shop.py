import pytest
from ozon_shop.shop import Shop, apply_coupon, delivery_fee, product_search, validate_email


@pytest.mark.smoke
def test_catalog():
    assert len(Shop().catalog()) == 3


@pytest.mark.smoke
def test_details():
    assert Shop().details(1)["price"] == 200000


@pytest.mark.smoke
def test_cart_add():
    shop = Shop()
    assert shop.add_to_cart(1, 2) == 2


def test_search():
    assert len(product_search("ноут")) == 1


def test_valid_email():
    assert validate_email("student@example.com") is True
    assert validate_email("bad-email") is False


def test_coupon_regression():
    assert apply_coupon(200000, "SAVE10") == 180000


def test_no_coupon():
    assert apply_coupon(200000, "OTHER") == 200000


def test_delivery_free():
    assert delivery_fee(12000, "Астана") == 0


def test_delivery_paid():
    assert delivery_fee(5000, "Алматы") == 1500


def test_cart_remove_and_sum():
    shop = Shop()
    shop.add_to_cart(2, 2)
    assert shop.subtotal() == 40000
    assert shop.remove_from_cart(2) == 2
    assert shop.subtotal() == 0


def test_checkout():
    shop = Shop()
    shop.add_to_cart(1)
    result = shop.checkout("student@example.com", "Астана", "SAVE10")
    assert result["total"] == 180000
    assert shop.cart == {}
    assert len(shop.order_history()) == 1


def test_negative_cases():
    shop = Shop()
    with pytest.raises(ValueError):
        shop.add_to_cart(999)
    with pytest.raises(ValueError):
        shop.checkout("bad", "Астана")
    with pytest.raises(ValueError):
        apply_coupon(-1, "SAVE10")
