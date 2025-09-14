class car:
    def __init__(self, name, model, year):
        self.name = name
        self.model = model
        self.year = year

    def start(self):
        return f"{self.name} {self.model} is starting."

    def stop(self):
        return f"{self.name} {self.model} is stopping." 
# Inheritance  car class
class ElectricCar(car):
    def __init__(self, name, model, year, battery_size):
        super().__init__(name, model, year)
        self.battery_size = battery_size

    def charge(self):
        return f"{self.name} {self.model} is charging its {self.battery_size}-kWh battery."
if __name__ == "__main__":
    my_car = car("Toyota", "Camry", 2020)
    print(my_car.start())
    print(my_car.stop())
# electric car class
    my_electric_car = ElectricCar("Tesla", "Model S", 2021, 100)
    print(my_electric_car.start())
    print(my_electric_car.charge())
    print(my_electric_car.stop())