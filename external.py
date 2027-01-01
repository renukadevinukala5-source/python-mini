class Book:    
    def __init__(self, title, author):         
        self.title = title         
        self.author = author         
        self.is_issued = False      
    def display(self):         
        status = "Issued" if self.is_issued else "Available"         
        print(self.title, "|", self.author, "|", status) 
class Library:     
    def __init__(self):         
        self.books = []      
    def add_book(self, book):         
        self.books.append(book)         
        print("Book added:", book.title)    
    def display_books(self):        
        print("\nLibrary Books:")         
        for book in self.books:             
            book.display()      
    def issue_book(self, title):         
        for book in self.books:             
            if book.title.lower() == title.lower():                 
                if not book.is_issued:                     
                    book.is_issued = True                     
                    print("Book issued:", book.title)                 
                else:                     
                    print("Book is already issued.")                 
                return         
            print("Book not found.")      
    def return_book(self, title):         
        for book in self.books:             
            if book.title.lower() == title.lower():                 
                if book.is_issued:                     
                    book.is_issued = False                   
                    print("Book returned:", book.title)                 
                else:                     
                    print("Book was not issued.")                 
                return         
            print("Book not found.") 
library = Library() 
library.add_book(Book("Python Basics", "A. Kumar")) 
library.add_book(Book("Data Structures", "B. Rao")) 
library.display_books() 
library.issue_book("Python Basics") 
library.display_books() 
library.return_book("Python Basics") 
library.display_books()  