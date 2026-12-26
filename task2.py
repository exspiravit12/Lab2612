import datetime
import json
import pickle


class Book:
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year

    def show_info(self):
        print(f"{self.title}, {self.author}, {self.year}")

    def get_age(self):
        return datetime.datetime.now().year - self.year


class BookEncoder(json.JSONEncoder):
    def default(self, obj):
        if isinstance(obj, Book):
            return {
                "title": obj.title,
                "author": obj.author,
                "year": obj.year
            }
        return super().default(obj)


if __name__ == "__main__":
    book = Book("Солярис", "Станислав Лем", 1961)

    print("Исходный объект:")
    book.show_info()
    print(f"Возраст книги: {book.get_age()}")

    with open("book.json", "w", encoding="utf-8") as file:
        json.dump(book, file, cls=BookEncoder, indent=4, ensure_ascii=False)

    with open("book.json", "r", encoding="utf-8") as file:
        loaded_data = json.load(file)

    json_book = Book(loaded_data["title"], loaded_data["author"],
                     loaded_data["year"])

    print("\nПосле загрузки из JSON:")
    json_book.show_info()
    print(f"Возраст книги: {json_book.get_age()}")

    with open("book.pkl", "wb") as file:
        pickle.dump(book, file)

    with open("book.pkl", "rb") as file:
        pickle_book = pickle.load(file)

    print("\nПосле загрузки из Pickle:")
    pickle_book.show_info()
    print(f"Возраст книги: {pickle_book.get_age()}")