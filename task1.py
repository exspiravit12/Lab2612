import json
import pickle
import datetime


class Car:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year

    def show_info(self):
        print(f"{self.brand}, {self.model}, {self.year}")

    def get_age(self):
        return datetime.datetime.now().year - self.year

    def to_dict(self):
        return {
            "brand": self.brand,
            "model": self.model,
            "year": self.year
        }


car = Car("Jeep", "Liberty", 2010)
car.show_info()
print(car.get_age())

data = car.to_dict()
with open("car.json", "w", encoding="utf-8") as file:
    json.dump(data, file, indent=4)

with open("car.json", "r", encoding="utf-8") as file:
    loaded_data = json.load(file)
    print(loaded_data)

loaded_car = Car(loaded_data["brand"], loaded_data["model"], loaded_data["year"])
loaded_car.show_info()

with open("car.pkl", "wb") as file:
    pickle.dump(car, file)

with open("car.pkl", "rb") as file:
    pickle_car = pickle.load(file)
    pickle_car.show_info()



