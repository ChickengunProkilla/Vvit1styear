from .vehicle import Vehicle


class Truck(Vehicle):
    def __init__(self, brand, model, year, max_load):
        super().__init__(brand, model, year)
        self.max_load = max_load

    def get_info(self):
        base = super().get_info()
        return f"Грузовик: {base}, макс. загрузка: {self.max_load}"
    def move(self):
         return "Грузовик едет по шоссе"
