# Christopher A. Lee
# ENBC 322
# Dr. Kyunghun Lee
# Homework 2.5
# 10/02/2025

# Part 1
class Book:
    # Part 2
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.availability = True
    
    # Part 3
    def borrow(self):
        if self.availability is True:
            self.availability = False
            print(f"{self.title} by {self.author} has been borrowed.")
        else:
            print(f"{self.title} by {self.author} is currently unavailable. Please try again later.")
    
    # Part 4
    def return_book(self):
        if self.availability is False:
            self.availability = True
            print(f"{self.title} by {self.author} has been returned.")
        else:
            print(f"{self.title} by {self.author} has already been returned. Please verify with front desk if there is an issue,")

# Part 5
book1 = Book("Introduction to Algorithm Basics", "Simon Benny")
book2 = Book("10 Reasons Why You Should Visit South Korea!", "Armando Davis Lee")

book1.borrow()
book1.borrow()
book1.return_book()
book1.return_book()

book2.borrow()
book2.borrow()
book2.return_book()
book2.return_book()