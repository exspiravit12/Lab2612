import json
import pickle


class Stadium:
    def __init__(self, name, city, capacity):
        self.name = name
        self.city = city
        self.capacity = capacity

    def show_info(self):
        print(f"{self.name}, {self.city}, вместимость: {self.capacity}")

    def get_free_seats(self, occupied):
        if occupied < 0 or occupied > self.capacity:
            raise ValueError("Некорректное количество занятых мест")
        return self.capacity - occupied


class StadiumAdapter:
    def __init__(self, stadium_obj):
        self.stadium = stadium_obj

    def to_dict(self):
        return {
            "name": self.stadium.name,
            "city": self.stadium.city,
            "capacity": self.stadium.capacity
        }

    @staticmethod
    def from_dict(data):
        return Stadium(data["name"], data["city"], data["capacity"])


if __name__ == "__main__":
    stadium = Stadium("ВЭБ Арена", "Москва", 30000)

    print("Исходный объект:")
    stadium.show_info()
    print(f"Свободных мест: {stadium.get_free_seats(25000)}")

    adapter = StadiumAdapter(stadium)

    with open("stadium.json", "w", encoding="utf-8") as file:
        json.dump(adapter.to_dict(), file, indent=4, ensure_ascii=False)

    with open("stadium.json", "r", encoding="utf-8") as file:
        loaded_data = json.load(file)

    json_stadium = StadiumAdapter.from_dict(loaded_data)

    print("\nПосле загрузки из JSON:")
    json_stadium.show_info()
    print(f"Свободных мест: {json_stadium.get_free_seats(25000)}")

    with open("stadium.pkl", "wb") as file:
        pickle.dump(stadium, file)

    with open("stadium.pkl", "rb") as file:
        pickle_stadium = pickle.load(file)

    print("\nПосле загрузки из Pickle:")
    pickle_stadium.show_info()
    print(f"Свободных мест: {pickle_stadium.get_free_seats(25000)}")