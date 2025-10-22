class Library:
    def __init__(self, name, member_id):
        self.name = name
        self.member_id = member_id
        self._borrowed_books = []

    def borrow_book(self, book_name):
        if book_name not in self._borrowed_books:
            self._borrowed_books.append(book_name)
            print(f"{book_name} is available for {self.name} to borrow.")
            print("======================================================")
        else:
            print(f"{book_name} has already been borrowed by {self.name}.")
            print("======================================================")
    
    def return_book(self, book_name):
        if book_name in self._borrowed_books:
            self._borrowed_books.remove(book_name)
            print(f"returning {book_name} to the library from {self.name}")
            print("======================================================")
        else:
            print(f"the book {book_name} is not in {self.name}'s borrowed books list. ")
            print("===================================================================")
    
    def show_books(self):
        if self._borrowed_books:
            print(f"{self.name} has borrowed:")
            for books in self._borrowed_books:
                print(f"- {books}")
                print("============================")
        else:
            print(f"{self.name} has not borrowed anything.")
            print("=======================================")
    
    def borrowed_books_list(self):
        return list(self._borrowed_books)

member1 = Library(name="Gru", member_id="sT34Lm00n")
print(f"Hello {member1.name} ID: {member1.member_id}")
member1.borrow_book("Animal Farm, George Orwell")
member1.show_books()
member1.return_book("Animal Farm, George Orwell")
member1.show_books()
