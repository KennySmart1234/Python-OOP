class FuelAttendant:
    def __init__(self, attendant_name, dispenser):
        self._attendant_name = attendant_name
        self._transactions = []
        self._dispenser = dispenser