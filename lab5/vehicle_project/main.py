from models.car import Car
from models.truck import Truck
from models.motorcycle import Motorcycle


def main():
    for v in (Car("Dodge", "Charger", 2019, 4),
              Truck("Volvo", "FH16", 2020, 20),
              Motorcycle("Yamaha", "YZF-R7", 2023, False)):
        print(v.get_info())


if __name__ == "__main__":
    main()
