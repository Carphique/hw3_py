class Library:
    def __init__(self, name, address, books_count):
        self.name = name
        self.address = address
        self.books_count = books_count

    def __add__(self, value):
        return Library(self.name, self.address, self.books_count + value)

    def __iadd__(self, value):
        self.books_count += value
        return self

    def __gt__(self, other):
        return self.books_count > other.books_count

    def __eq__(self, other):
        return self.books_count == other.books_count

lib1 = Library("Центральна", "вул. Садова 67", 1000)
lib2 = Library("Шкільна", "вул. Щербатюк", 500)

print(f"Чи в першій бібліотеці більше книг? {lib1 > lib2}")
lib2 += 600
print(f"Тепер у другій бібліотеці {lib2.books_count} книг")