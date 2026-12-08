from src.product import Product


class Category:
    """
    Класс для группировки товаров.
    """

    category_count: int = 0
    product_count: int = 0

    def __init__(self, name: str, description: str, products: list[Product]) -> None:
        self.name = name
        self.description = description
        self.__products = products

        Category.category_count += 1
        Category.product_count += len(products)

    def middle_price(self) -> float:
        """
        Возвращает среднюю цену товаров в категории.
        """

        total_price = sum(product.price for product in self.__products)

        try:
            return total_price / len(self.__products)
        except ZeroDivisionError:
            return 0

    def add_product(self, product: Product) -> None:
        """
        Добавляет товар в категорию.
        """
        if not isinstance(product, Product):
            raise TypeError("Можно добавлять только объекты Product и его наследников")
        self.__products.append(product)
        Category.product_count += 1

    @property
    def products(self) -> str:
        """
        Возвращает список товаров строкой.
        """
        products_str = ""

        for product in self.__products:
            products_str += f"{str(product)}\n"

        return products_str

    def __str__(self) -> str:
        """
        Строковое представление категории.
        """
        total_quantity = 0

        for product in self.__products:
            total_quantity += product.quantity

        return f"{self.name}, количество продуктов: {total_quantity} шт."

    def __repr__(self) -> str:
        return f"Category(" f"name={self.name!r}, " f"products={len(self.__products)})"
