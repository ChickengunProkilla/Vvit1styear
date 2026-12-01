class Garage:
    def __init__(self):
        self.vehicles = []

    def add_vehicle(self, vehicle):
        self.vehicles.append(vehicle)

    def remove_vehicle(self, vehicle):
        if vehicle in self.vehicles:
            self.vehicles.remove(vehicle)
            return True
        return False

    def show_all(self):
        if not self.vehicles:
            print("Гараж пуст.")
            return
        for vehicle in self.vehicles:
            print(vehicle)

    def find_by_brand(self, brand):
        return [v for v in self.vehicles
                if v.brand.lower() == brand.lower()]
