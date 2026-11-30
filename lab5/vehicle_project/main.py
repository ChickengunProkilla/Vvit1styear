from models.vehicle import Vehicle
from models.car import Car


def main():
    try:
        Vehicle("Generic", "Base", 2024)
    except TypeError as e:
        print("Нельзя создать Vehicle напрямую:", e)

    car = Car("Toyota", "Camry", 2024, 4)
    print("Car.move():", car.move())


if __name__ == "__main__":
    main()
