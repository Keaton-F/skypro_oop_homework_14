import pytest

from src.category import Category
from src.product import LawnGrass, Product, Smartphone


@pytest.fixture(autouse=True)
def reset_counters():
    # Сброс счётчиков
    Category.category_count = 0
    Category.product_count = 0


def test_middle_price():
    p1 = Product("A", "Desc", 100, 2)
    p2 = Product("B", "Desc", 200, 3)

    category = Category("Phones", "Desc", [p1, p2])

    assert category.middle_price() == 150


def test_middle_price_empty_category():
    category = Category("Empty", "Desc", [])

    assert category.middle_price() == 0


def test_category_initialization():
    p1 = Product("A", "D", 10, 1)
    p2 = Product("B", "D2", 20, 2)

    category = Category("TestCat", "TestDesc", [p1, p2])

    assert category.name == "TestCat"
    assert category.description == "TestDesc"

    assert "A, 10 руб. Остаток: 1 шт." in category.products
    assert "B, 20 руб. Остаток: 2 шт." in category.products

    assert Category.category_count == 1
    assert Category.product_count == 2


def test_multiple_categories_and_products():
    p1 = Product("A", "D", 10, 1)
    p2 = Product("B", "D2", 20, 2)
    p3 = Product("C", "D3", 30, 3)

    Category("Cat1", "Desc1", [p1, p2])
    Category("Cat2", "Desc2", [p3])

    assert Category.category_count == 2
    assert Category.product_count == 3


def test_add_product():
    category = Category("Phones", "Phones", [])

    product = Product("iPhone", "128GB", 100000, 10)

    category.add_product(product)

    assert "iPhone" in category.products
    assert Category.product_count == 1


def test_products_property():
    product = Product("Samsung", "Desc", 100000, 5)

    category = Category("Phones", "Desc", [product])

    expected = "Samsung, 100000 руб. Остаток: 5 шт.\n"

    assert category.products == expected


def test_category_str():
    p1 = Product("Samsung", "Desc", 100000, 5)

    p2 = Product("iPhone", "Desc", 200000, 2)

    category = Category("Смартфоны", "Телефоны", [p1, p2])

    assert str(category) == ("Смартфоны, количество продуктов: 7 шт.")


def test_add_smartphone():
    category = Category("Телефоны", "Desc", [])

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

    category.add_product(smartphone)

    assert "Samsung" in category.products


def test_add_lawngrass():
    category = Category("Газон", "Desc", [])

    grass = LawnGrass(
        "Газон",
        "Desc",
        500,
        20,
        "Россия",
        "7 дней",
        "Зеленый",
    )

    category.add_product(grass)

    assert "Газон" in category.products


def test_add_invalid_product():
    category = Category("Phones", "Desc", [])

    with pytest.raises(TypeError):
        category.add_product("Not a product")
