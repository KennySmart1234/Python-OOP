
class Fuel:
    def __init__(self, fuel_type, price, quantity = 50):
        if quantity < 50:
            raise ValueError("Quantity should not below 50")
        if price < 100:
            raise ValueError("Fuel price should not be less than 100")

        self._fuel_type = fuel_type
        self._price = price
        self._quantity = quantity

    def get_fuel_type(self):
        return self._fuel_type

    def set_price(self, price):
        if price < 100:
            raise ValueError("Fuel price should not be less than 100")
        self._price = price

    def get_price(self):
        return self._price

    def set_quantity(self, quantity):
        if quantity < 50:
            raise ValueError("Quantity should not below 50")
        self._quantity = quantity

    def get_quantity(self):
        return self._quantity


    def reduce_quantity(self, quantity):
        if quantity > self._quantity:
            raise ValueError(f"Quantity should not be Greater than Available {self._fuel_type.name} quantity")
        self._quantity -= quantity

