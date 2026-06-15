from src.product import Product


def test_product_initialization():
    product = Product("Test", "Desc", 100.0, 5)

    assert product.name == "Test"
    assert product.description == "Desc"
    assert product.price == 100.0
    assert product.quantity == 5


def test_new_product():
    data = {
        "name": "Samsung",
        "description": "256GB",
        "price": 100000,
        "quantity": 5,
    }

    product = Product.new_product(data)

    assert isinstance(product, Product)
    assert product.name == "Samsung"
    assert product.description == "256GB"
    assert product.price == 100000
    assert product.quantity == 5


def test_price_setter():
    product = Product("Samsung", "Desc", 100000, 5)

    product.price = 120000

    assert product.price == 120000


def test_price_setter_negative(capsys):
    product = Product("Samsung", "Desc", 100000, 5)

    product.price = -1

    captured = capsys.readouterr()

    assert captured.out.strip() == (
        "Цена не должна быть нулевая или отрицательная"
    )

    assert product.price == 100000


def test_price_setter_zero(capsys):
    product = Product("Samsung", "Desc", 100000, 5)

    product.price = 0

    captured = capsys.readouterr()

    assert captured.out.strip() == (
        "Цена не должна быть нулевая или отрицательная"
    )

    assert product.price == 100000