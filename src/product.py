class Product:
    """
    Представляет товар в каталоге.

    Attributes:
        name (str): Название товара
        description (str): Краткое описание товара
        quantity (int): Количество товара в наличии
    """

    def __init__(self, name: str, description: str, price: float, quantity: int) -> None:
        self.name = name
        self.description = description
        self.__price = price
        self.quantity = quantity

    @property
    def price(self) -> float:
        """
        Геттер цены товара.
        """
        return self.__price

    @price.setter
    def price(self, new_price: float) -> None:
        """
        Сеттер цены товара.
        """
        if new_price > 0:
            self.__price = new_price
        else:
            print("Цена не должна быть нулевая или отрицательная")

    @classmethod
    def new_product(cls, product_data: dict) -> "Product":
        """
        Создает объект Product из словаря.
        """
        return cls(
            product_data["name"],
            product_data["description"],
            product_data["price"],
            product_data["quantity"],
        )

    def __str__(self) -> str:
        """
        Строковое представление товара.
        """
        return f"{self.name}, {self.price} руб. Остаток: {self.quantity} шт."

    def __add__(self, other: "Product") -> float:
        """
        Возвращает общую стоимость товаров на складе.
        """
        if not isinstance(other, Product):
            return NotImplemented

        return (self.price * self.quantity) + (other.price * other.quantity)

    def __repr__(self) -> str:
        return (
            f"Product("
            f"name={self.name!r}, "
            f"price={self.price}, "
            f"quantity={self.quantity})"
        )