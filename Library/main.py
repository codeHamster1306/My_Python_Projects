class Book:
    def __init__(self, title, author, isbn, availableCopies):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.availableCopies = availableCopies

    def borrowed(self):
        if self.availableCopies > 0:
            self.availableCopies -= 1
            return True
        return False

    def returned_book(self):
        self.availableCopies += 1

    def __str__(self):
        return f"Book name:{self.title} Book author: {self.author} Book isbn: {self.isbn} (available copies: {self.availableCopies})"

class Member:
    def __init__(self, name, memberId):
        self.name = name
        self.memberId = memberId
        self.borrowedBooks = [] #borrowedBooks is a list of books borrowed by the member

    def borrow_book(self,book):
        if book.borrowed():
            self.borrowedBooks.append(book)
            return f"{book.title} borrowed successfully"
        return "No copies available"

    def return_book(self, book):
        if book in self.borrowedBooks:
            book.returned_book()
            self.borrowedBooks.remove(book)
            return f"{book.title} returned successfully"
        return "You don't have this book"

    def __str__(self):
        return f"Member name: {self.name} Member ID: {self.memberId}"


class Library:
    books = []
    def __init__(self, name):
        self.name = name
        # self.books = [] #books is a list of all the books available in the library

    def add_books(self, book):
        self.books.append(book)

    def remove_books(self, book):
        if book in self.books:
            self.books.remove(book)

    def showBooks(self):
        # return f"list {self.books}"
        print(self.books)


lib = Library("Modern Library")
book1 = Book("harry potter", "jkr", "0989098", 3)
book2 = Book("murder on the orient express", "agatha chistie", "09340934", 2)
member = Member("martha", "1234")

lib.add_books(book1)
lib.add_books(book2)
print(lib.showBooks())
print(member.borrow_book(book2))
print(member.return_book(book2))