from models.car import Car
from models.truck import Truck
from models.motorcycle import Motorcycle


def main():
    vehicles = [
        Car("Subaru", "Phantom", 2021, 4),
        Truck("Volvo", "FH16", 2020, 20),
        Motorcycle("Yamaha", "MT-07", 2023, False),
    ]

    for v in vehicles:
        print(v.move())
        print("  ", v.get_info())


if __name__ == "__main__":
    main()
