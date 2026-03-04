# Your code here
class Book:
    def __init__(self, title, author, year):
        
        self.title = title
        self.author = author
        self.year = year

    def __str__(self):
       
        return f"Book Title: {self.title}\nAuthor: {self.author}\nYear: {self.year}"

# Ejemplo:

if __name__ == "__main__":
    book1 = Book("The Great Gatsby", "F. Scott Fitzgerald", 1925)
    print(book1)
