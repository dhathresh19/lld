from abc import ABC, abstractmethod

class CartItem(ABC):
    @abstractmethod
    def display(self, indent: str):
        pass

    @abstractmethod
    def get_price(self) -> float:
        pass

class Product(CartItem):
    def __init__(self, name: str, price: float):
        self.name = name
        self.price = price

    def display(self, indent):
        print(f"{indent} Product: {self.name}")

    def get_price(self) -> float:
        return self.price

class ProductBundle(CartItem):
    def __init__(self, bundle_name: str):
        self.bundle_name = bundle_name
        self.items: list[CartItem] = []

    def add_item(self, item: CartItem):
        self.items.append(item)

    def display(self, indent):
        print(f"{indent} Bundle Name: {self.bundle_name}")
        for item in self.items:
            item.display()

    def get_price(self):
        total = 0.0

        for item in self.items:
            total += item.get_price()
        return total

if __name__ == "__main__":
    # create a single product and also a bundle and treat them as same
    pass