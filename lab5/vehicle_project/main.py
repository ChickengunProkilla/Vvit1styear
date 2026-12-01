from models import Vehicle, Car, Truck, Motorcycle, Bicycle
from garage import Garage

def main():
    car = Car("Dodge", "Challenger", 2019, 4)
    truck = Truck("Volvo", "FH16", 2020, max_load=20)
    moto = Motorcycle("Yamaha", "YZF-R7", 2021, False)
    bicycle = Bicycle("Trek", "FX 3", 2023, weight=12, gears=18)

    vehicles = [car, truck, moto, bicycle]

    for v in vehicles:
        print(v.move())
        print("  ", v.get_info())

    print("\n ТС в гараже")
    garage = Garage()
    for v in vehicles:
        garage.add_vehicle(v)

    garage.show_all()

    print("Поиск Trek")
    found = garage.find_by_brand("Trek")
    for v in found:
        print("  ", v)

if __name__ == "__main__":
    main()
