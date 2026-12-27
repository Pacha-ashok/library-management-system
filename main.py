
from models import Book, Member, Magazine, DVD

# Create one item of each type
book = Book("Python 101", 1, "A. Rao")
magazine = Magazine("Tech Monthly", 2, 5)
dvd = DVD("Python Tutorial", 3, 120)

# Create two members
alice = Member("Alice", 101)
bob = Member("Bob", 102, max_items=1)

# 1. Borrowing with error handling
try:
    alice.borrow(book)
    print("Alice borrowed:", book.describe())
except ValueError as e:
    print("Could not borrow:", e)

# Bob tries to borrow the same book
try:
    bob.borrow(book)
except ValueError as e:
    print("Could not borrow:", e)

# 2. Trigger borrowing-limit error
try:
    bob.borrow(magazine)
    print("Bob borrowed:", magazine.describe())

    bob.borrow(dvd)  # Should fail: limit is 1
except ValueError as e:
    print("Borrow limit error:", e)

# 3. Return the book successfully
try:
    fee = alice.return_item(book, 3)
    print("Alice returned the book. Late fee: Rs", fee)
except ValueError as e:
    print("Return error:", e)

# 4. Trigger invalid return error
try:
    alice.return_item(magazine, 3)
except ValueError as e:
    print("Return error:", e)

# 5. Polymorphism: one loop, no type checks
items = [book, magazine, dvd]

for item in items:
    print(
        item.describe(),
        "-> late fee for 3 days: Rs",
        item.late_fee(3)
    )

# 6. Class attribute shared by all objects
print("Total items created:", Book.total_items)

# 7. Prove encapsulation
try:
    print(book.__available)
except AttributeError as e:
    print("Cannot access private attribute:", e)

# Check availability after returning the book
print("Book availability:", book.is_available())
