#OOP Homework1: Book and EBook
#Task 1 + 2: Create a Book class and Encapsulation by protecting the price attribute
class Book:
    def __init__(self, title, author, price):
        self.title = title
        self.author = author
        self.__price = None #private attribute (encapsulation)
        self.price = price #use the setter so the check runs

    #Getter: read the price
    @property
    def price(self):
        return self.__price 

    #Setter: change the price with validation
    @price.setter
    def price(self, value): #setter: change with a check
        if value < 0:
            raise ValueError("Price cannot be negative")
        self.__price = value

    def info(self):
        return f"'{self.title}' by {self.author}, price: ${self.price}"

#Task3: EBook subclass (inheritance)
class EBook(Book):
    def __init__(self, title, author, price, file_size):
        super().__init__(title, author, price)   # reuse Book's constructor
        self.file_size = file_size               # new attribute (MB)

    def info(self):                              # override info()
        return f"{super().info()}, file size: {self.file_size} MB"


#Demonstration
if __name__ == "__main__":
    book = Book("Growth", "Nana", 10)
    print(book.info())

    book.price = 15
    print("New price:", book.price)

    try:
        book.price = -5
    except ValueError as error:
        print("Error:", error)

    try:
        print(book.__price)
    except AttributeError:
        print("Cannot access __price directly (it is protected)")

    print()

    ebook = EBook("Agriculture", "Niki", 8, 2.5)
    print(ebook.info())
    print("EBook is a Book?", isinstance(ebook, Book))


