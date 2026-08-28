from src.fuel import Fuel


class Dispenser:
    def __init__(self):
        self._number_of_fuel = 0
        self._fuels = {}

    def get_number_of_fuel(self):
        return self._number_of_fuel


    def create_fuel(self, fuel_type, price, quantity):
        new_fuel = Fuel(fuel_type, price, quantity)
        self._fuels[fuel_type] = new_fuel

        self._number_of_fuel += 1
        return new_fuel


    def get_available_type(self):
        return [fuel for fuel in self._fuels]

    def update_fuel_price(self, fuel_type, price):
        fuel = self._fuels[fuel_type]
        fuel._price = price
        return fuel

