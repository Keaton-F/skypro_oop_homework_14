import pytest
from src.product import Product
from src.category import Category


@pytest.fixture(autouse=True)
def reset_counters():
    # Сброс счётчиков
    Category.category_count = 0
    Category.product_count = 0


def test_category_initialization():
    p1 = Product("A", "D", 10, 1)
    p2 = Product("B", "D2", 20, 2)

    category = Category("TestCat", "TestDesc", [p1, p2])

    assert category.name == "TestCat"
    assert category.description == "TestDesc"
    assert len(category.products) == 2
    assert Category.category_count == 1
    assert Category.product_count == 2


def test_multiple_categories_and_products():
    p1 = Product("A", "D", 10, 1)
    p2 = Product("B", "D2", 20, 2)
    p3 = Product("C", "D3", 30, 3)

    c1 = Category("Cat1", "Desc1", [p1, p2])
    c2 = Category("Cat2", "Desc2", [p3])

    assert Category.category_count == 2
    assert Category.product_count == 3
