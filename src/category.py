from src.product import Product


class Category:
    """
    Класс для группировки товаров

    Attributes:
        category_count (int): Общее количество созданных категорий
        product_count (int): Общее количество уникальных товаров во всех категориях
        name (str): Название категории
        description (str): Описание категории
        products (list[Product]): Список объектов товаров, входящих в категорию
    """

    category_count: int = 0
    product_count: int = 0

    def __init__(self, name: str, description: str, products: list[Product]) -> None:
        """
        Инициализирует экземпляр категории и обновляет счетчики

        Args:
            name: Название
            description: Описание
            products: Список экземпляров класса Product
        """
        self.name: str = name
        self.description: str = description
        self.products: list[Product] = products

        Category.category_count += 1
        Category.product_count += len(products)

    def __repr__(self) -> str:
        """
        Возвращает строковое представление категории

        Returns:
            str: Информация о названии и количестве товаров в данной категории
        """
        return f"Category(name={self.name!r}, products={len(self.products)})"
