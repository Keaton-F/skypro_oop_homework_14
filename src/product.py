class Product:
    """
    Представляет товар в каталоге

    Attributes:
        name (str): Название товара
        description (str): Краткое описание товара
        price (float): Стоимость товара
        quantity (int): Количество товара в наличии
    """

    def __init__(self, name: str, description: str, price: float, quantity: int) -> None:
        """
        Инициализирует экземпляр товара

        Args:
            name: Название
            description: Описание
            price: Цена за единицу
            quantity: Остаток на складе
        """
        self.name: str = name
        self.description: str = description
        self.price: float = price
        self.quantity: int = quantity

    def __repr__(self) -> str:
        """
        Возвращает строковое представление объекта для разработчиков.

        Returns:
            str: Форматированная строка с ключевыми атрибутами товара.
        """
        return f"Product(name={self.name!r}, price={self.price}, quantity={self.quantity})"
