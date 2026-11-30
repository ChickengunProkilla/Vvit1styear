from .vehicle import Vehicle


class Motorcycle(Vehicle):
    def __init__(self, brand, model, year, has_sidecar):
        super().__init__(brand, model, year)
        self.has_sidecar = has_sidecar

    def get_info(self):
        base = super().get_info()
        sidecar = "с коляской" if self.has_sidecar else "без коляски"
        return f"Мотоцикл: {base}, {sidecar}"
    def move(self):
        return "Мотоцикл едет по дворам"
