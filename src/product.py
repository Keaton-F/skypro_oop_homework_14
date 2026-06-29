from abc import ABC, abstractmethod
from typing import Self


class BaseProduct(ABC):
    """
    Абстрактный базовый класс для всех продуктов.
    """

    @classmethod
    @abstractmethod
    def new_product(cls, product_data: dict) -> Self:
        """
        Создает объект продукта из словаря.
        """
        raise NotImplementedError


class CreationLoggerMixin:
    """
    Миксин для вывода информации о созданном объекте.
    """

    def __init__(self, *args: object, **kwargs: object) -> None:
        """
        Выводит информацию о созданном объекте.
        """
        super().__init__(*args, **kwargs)
        print(repr(self))


class Product(CreationLoggerMixin, BaseProduct):
    """
    Представляет товар в каталоге.

    Attributes:
        name (str): Название товара
        description (str): Краткое описание товара
        quantity (int): Количество товара в наличии
    """

    def __init__(self, name: str, description: str, price: float, quantity: int) -> None:
        if quantity <= 0:
            raise ValueError("Товар с нулевым или отрицательным количеством не может быть добавлен")

        self.name = name
        self.description = description
        self.__price = price
        self.quantity = quantity

        super().__init__()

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
    def new_product(cls, product_data: dict) -> Self:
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

        if type(self) is not type(other):
            raise TypeError("Нельзя складывать продукты разных типов")

        return (self.price * self.quantity) + (other.price * other.quantity)

    def __repr__(self) -> str:
        return (
            f"{self.__class__.__name__}("
            f"{self.name!r}, "
            f"{self.description!r}, "
            f"{self.price!r}, "
            f"{self.quantity!r})"
        )


class Smartphone(Product):
    """
    Представляет смартфон.

    Attributes:
        efficiency (float): Производительность
        model (str): Модель
        memory (int): Объем встроенной памяти
        color (str): Цвет
    """

    def __init__(
        self,
        name: str,
        description: str,
        price: float,
        quantity: int,
        efficiency: float,
        model: str,
        memory: int,
        color: str,
    ) -> None:
        """
        Инициализирует экземпляр смартфона.
        """
        super().__init__(name, description, price, quantity)

        self.efficiency = efficiency
        self.model = model
        self.memory = memory
        self.color = color


class LawnGrass(Product):
    """
    Представляет газонную траву.

    Attributes:
        country (str): Страна-производитель
        germination_period (str): Срок прорастания
        color (str): Цвет
    """

    def __init__(
        self,
        name: str,
        description: str,
        price: float,
        quantity: int,
        country: str,
        germination_period: str,
        color: str,
    ) -> None:
        """
        Инициализирует экземпляр газонной травы.
        """
        super().__init__(name, description, price, quantity)

        self.country = country
        self.germination_period = germination_period
        self.color = color
