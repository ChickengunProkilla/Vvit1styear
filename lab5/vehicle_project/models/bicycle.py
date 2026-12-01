from models.vehicle import Vehicle

class Bicycle(Vehicle):
    def __init__(self, brand, model, year, weight, gears):
        super().__init__(brand, model, year)
        self.weight = weight 
        self.gears = gears   

    def get_info(self):
        base_info = super().get_info()
        return f"Велосипед: {base_info}, вес: {self.weight}, скоростей: {self.gears}"

    def move(self):
        return "Велосипед едет по велодорожке"