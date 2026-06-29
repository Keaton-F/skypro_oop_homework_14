import pytest

from src.product import BaseProduct, LawnGrass, Product, Smartphone


def test_base_product_is_abstract():
    with pytest.raises(TypeError):
        BaseProduct()


def test_product_zero_quantity():
    with pytest.raises(
        ValueError,
        match="Товар с нулевым или отрицательным количеством не может быть добавлен",
    ):
        Product("Test", "Desc", 100, 0)


def test_creation_logger_mixin(capsys):
    Product("Samsung", "Desc", 100000, 5)

    captured = capsys.readouterr()

    assert "Product(" in captured.out
    assert "Samsung" in captured.out
    assert "100000" in captured.out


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

    assert captured.out.strip().splitlines()[-1] == "Цена не должна быть нулевая или отрицательная"

    assert product.price == 100000


def test_price_setter_zero(capsys):
    product = Product("Samsung", "Desc", 100000, 5)

    product.price = 0

    captured = capsys.readouterr()

    assert captured.out.strip().splitlines()[-1] == "Цена не должна быть нулевая или отрицательная"

    assert product.price == 100000


def test_product_str():
    product = Product("Samsung", "Desc", 100000, 5)

    assert str(product) == "Samsung, 100000 руб. Остаток: 5 шт."


def test_product_add():
    product1 = Product("Samsung", "Desc", 100000, 5)

    product2 = Product("iPhone", "Desc", 200000, 2)

    assert product1 + product2 == 900000


def test_smartphone_initialization():
    smartphone = Smartphone(
        "Samsung",
        "Desc",
        100000,
        5,
        95.5,
        "S23",
        256,
        "Black",
    )

    assert smartphone.name == "Samsung"
    assert smartphone.price == 100000
    assert smartphone.quantity == 5
    assert smartphone.efficiency == 95.5
    assert smartphone.model == "S23"
    assert smartphone.memory == 256
    assert smartphone.color == "Black"


def test_lawngrass_initialization():
    grass = LawnGrass(
        "Газон",
        "Desc",
        500,
        20,
        "Россия",
        "7 дней",
        "Зеленый",
    )

    assert grass.name == "Газон"
    assert grass.price == 500
    assert grass.quantity == 20
    assert grass.country == "Россия"
    assert grass.germination_period == "7 дней"
    assert grass.color == "Зеленый"


def test_add_different_product_types():
    smartphone = Smartphone(
        "Samsung",
        "Desc",
        100000,
        5,
        95.5,
        "S23",
        256,
        "Black",
    )

    grass = LawnGrass(
        "Газон",
        "Desc",
        500,
        20,
        "Россия",
        "7 дней",
        "Зеленый",
    )

    with pytest.raises(TypeError):
        smartphone + grass
