from abc import ABC, abstractmethod

class Pizza(ABC):
    @abstractmethod
    def get_description(self):
        pass
    def get_cost(self):
        pass

class PlainPizza(Pizza):
    def get_description(self) -> str:
        return "Plain Pizza"

    def get_cost(self) -> float:
        return 100.0

class MargheritaPizza(Pizza):
    def get_description(self) -> str:
        return "Margherita Pizza"
    
    def get_cost(self) -> float:
        return 150.0

class PizzaDecorator(Pizza):
    def __init__(self, pizza: Pizza):
        self.pizza = pizza

class Olives(PizzaDecorator):
    def get_description(self):
        return self.pizza.get_description() + ", with Olives"

    def get_cost(self):
        return self.pizza.get_cost() + 20.0

class ExtraCheese(PizzaDecorator):
    def get_description(self):
        return self.pizza.get_description() + ", with extra cheese"

    def get_cost(self):
        return self.pizza.get_cost() + 10.0


if __name__ == "__main__":
    base_pizza = PlainPizza()
    with_olives = Olives(base_pizza)
    print(with_olives.get_description())
    print(with_olives.get_cost())
    
    
    