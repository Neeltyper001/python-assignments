class Book:
    def __init__(self, title, author, price):
        self.title = title
        self.author = author
        self.price = price

    def discount(self, percent):
        discount_percent = percent/100
        discounted_price = self.price - (self.price * discount_percent )  
        return discounted_price     

    def __str__(self):
        return f"{self.title} {self.author} {self.price}"

books = list() 

for book in range(0,5):
    print("****************************")
    book_name = input("Enter the new book title ==> ")
    author_name = input(f"Enter the author name for {book_name} ==> ")
    price = int(input(f"Enter the price for the book {book_name} ==> "))
    print("****************************")
    books.append(Book(book_name , author_name, price))

# find books by author
def find_by_author(books, name):
    for book in books:
        if book.book_name == name:
            print(book.book_name)

# Print books sorted by price

sorted(books, key=lambda book : book.price)

for book in books:
    print(book)

print(max(books,key = lambda book: book.price))
print(min(books,key = lambda book: book.price))
print(books[0].discount(15))


