from dataclasses import dataclass
from typing import Optional

@dataclass(frozen=True)
class BurgerMeal:
    # Required attributes
    burger_type: str
    patty: str

    # Optional attributes
    has_cheese: bool
    toppings: list[str]
    sides: Optional[str]
    drink: Optional[str]

class BurgerBuilder:
    def __init__(self, burger_type: str, patty: str):
        # Required attributes
        self._burger_type: str = burger_type
        self._patty: str = patty

        # Optional attributes
        self._has_cheese: bool = False
        self._toppings: list[str] = []
        self._sides: Optional[str] = None
        self._drink: Optional[str] = None

    def with_cheese(self, has_cheese: bool) -> "BurgerBuilder":
        self._has_cheese = has_cheese
        return self

    def with_toppings(self, toppings: list[str]) -> "BurgerBuilder":
        self._toppings = toppings
        return self

    def with_sides(self, sides: str) -> "BurgerBuilder":
        self._sides = sides
        return self

    def with_drink(self, drink: str) -> "BurgerBuilder":
        self._drink = drink
        return self

    def build(self) -> BurgerMeal:
        return BurgerMeal(burger_type=self._burger_type,
                          patty=self._patty,
                          has_cheese=self._has_cheese,
                          toppings=self._toppings,
                          sides=self._sides,
                          drink=self._drink)


if __name__ == "__main__":
    burger_meal = BurgerBuilder(burger_type="wheat", patty="chicken").with_cheese(has_cheese=True).with_sides("fries").build()
    print(burger_meal)



