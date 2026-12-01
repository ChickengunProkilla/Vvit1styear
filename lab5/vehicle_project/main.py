from models.car import Car
from models.truck import Truck
from models.motorcycle import Motorcycle
from garage import Garage


def main():
    garage = Garage()
    garage.add_vehicle(Car("Dodge", "Challenger", 2019, 4))
    garage.add_vehicle(Truck("Volvo", "FH16", 2020, 20))
    garage.add_vehicle(Motorcycle("Yamaha", "YZF-R7", 2021, False))

    print("Все Авто")
    garage.show_all()

    print("\n Поиск по марке 'Dodge'")
    for v in garage.find_by_brand("Dodge"):
        print(v)

if __name__ == "__main__":
    main()
