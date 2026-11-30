
from models.car import Car 

def main():
    car = Car("Dodge", "Challenger", 2019, doors=4) 
    
    car.accelerate(60)
    print(car.get_info())
    car.brake(30)
    print(car)

if __name__ == "__main__":
    main()
