class Book:
    """Class representing a book in the library."""
    
    def __init__(self, title, author, isbn):
        """Initialize a book with title, author, ISBN, and availability."""
        self.title = title
        self.author = author
        self.isbn = isbn
        self.available = True
    
    def display_info(self):
        """Display book information including availability."""
        availability = "Available" if self.available else "Borrowed"
        print(f"Title: {self.title}")
        print(f"Author: {self.author}")
        print(f"ISBN: {self.isbn}")
        print(f"Status: {availability}")
        print("-" * 30)


class Member:
    """Class representing a library member."""
    
    def __init__(self, name, membership_id):
        """Initialize a member with name, ID, and an empty borrowed books list."""
        self.name = name
        self.membership_id = membership_id
        self.borrowed_books = []
    
    def borrow_book(self, book):
        """Allow a member to borrow a book if it's available."""
        if not isinstance(book, Book):
            print("Invalid book object.")
            return False
        
        if not book.available:
            print(f"Sorry, '{book.title}' is currently not available.")
            return False
        
        # Check if member has already borrowed this book
        if book in self.borrowed_books:
            print(f"You have already borrowed '{book.title}'.")
            return False
        
        # Borrow the book
        book.available = False
        self.borrowed_books.append(book)
        print(f"'{book.title}' has been borrowed successfully by {self.name}.")
        return True
    
    def return_book(self, book):
        """Allow a member to return a borrowed book."""
        if not isinstance(book, Book):
            print("Invalid book object.")
            return False
        
        if book not in self.borrowed_books:
            print(f"'{book.title}' is not borrowed by {self.name}.")
            return False
        
        # Return the book
        book.available = True
        self.borrowed_books.remove(book)
        print(f"'{book.title}' has been returned successfully by {self.name}.")
        return True
    
    def display_borrowed_books(self):
        """Display all books currently borrowed by the member."""
        if not self.borrowed_books:
            print(f"{self.name} has not borrowed any books.")
            return
        
        print(f"Books borrowed by {self.name}:")
        for book in self.borrowed_books:
            print(f"  - {book.title} by {book.author} (ISBN: {book.isbn})")


class Library:
    """Class representing the library system."""
    
    def __init__(self, name):
        """Initialize the library with a name and empty collections."""
        self.name = name
        self.books = []
        self.members = []
    
    def add_book(self, book):
        """Add a book to the library collection."""
        if not isinstance(book, Book):
            print("Invalid book object.")
            return False
        
        # Check if book with same ISBN already exists
        for existing_book in self.books:
            if existing_book.isbn == book.isbn:
                print(f"Book with ISBN {book.isbn} already exists in the library.")
                return False
        
        self.books.append(book)
        print(f"'{book.title}' has been added to the library.")
        return True
    
    def remove_book(self, isbn):
        """Remove a book from the library by ISBN."""
        for book in self.books:
            if book.isbn == isbn:
                if not book.available:
                    print(f"'{book.title}' is currently borrowed and cannot be removed.")
                    return False
                self.books.remove(book)
                print(f"'{book.title}' has been removed from the library.")
                return True
        
        print(f"No book found with ISBN: {isbn}")
        return False
    
    def register_member(self, member):
        """Register a new member to the library."""
        if not isinstance(member, Member):
            print("Invalid member object.")
            return False
        
        # Check if member ID already exists
        for existing_member in self.members:
            if existing_member.membership_id == member.membership_id:
                print(f"Member with ID {member.membership_id} already exists.")
                return False
        
        self.members.append(member)
        print(f"{member.name} has been registered as a member.")
        return True
    
    def search_book(self, search_term):
        """Search for books by title, author, or ISBN."""
        found_books = []
        
        for book in self.books:
            if (search_term.lower() in book.title.lower() or
                search_term.lower() in book.author.lower() or
                search_term in book.isbn):
                found_books.append(book)
        
        if not found_books:
            print(f"No books found matching '{search_term}'.")
            return []
        
        print(f"Found {len(found_books)} book(s) matching '{search_term}':")
        for book in found_books:
            book.display_info()
        
        return found_books
    
    def display_all_books(self):
        """Display all books in the library."""
        if not self.books:
            print("The library has no books.")
            return
        
        print(f"All books in {self.name}:")
        print("=" * 40)
        for book in self.books:
            book.display_info()
    
    def display_all_members(self):
        """Display all registered members."""
        if not self.members:
            print("The library has no registered members.")
            return
        
        print(f"All members of {self.name}:")
        print("=" * 40)
        for member in self.members:
            print(f"Name: {member.name}")
            print(f"Member ID: {member.membership_id}")
            print(f"Books Borrowed: {len(member.borrowed_books)}")
            member.display_borrowed_books()
            print("-" * 30)


# Example usage and demonstration
def main():
    # Create a library
    library = Library("City Central Library")
    
    # Create some books
    book1 = Book("The Great Gatsby", "F. Scott Fitzgerald", "978-0-7432-7356-5")
    book2 = Book("To Kill a Mockingbird", "Harper Lee", "978-0-06-112008-4")
    book3 = Book("1984", "George Orwell", "978-0-452-28423-4")
    book4 = Book("Pride and Prejudice", "Jane Austen", "978-0-14-143951-8")
    
    # Add books to library
    library.add_book(book1)
    library.add_book(book2)
    library.add_book(book3)
    library.add_book(book4)
    
    # Create members
    member1 = Member("Alice Johnson", "M001")
    member2 = Member("Bob Smith", "M002")
    
    # Register members
    library.register_member(member1)
    library.register_member(member2)
    
    print("\n" + "=" * 50)
    print("LIBRARY MANAGEMENT SYSTEM DEMONSTRATION")
    print("=" * 50 + "\n")
    
    # Display all books
    library.display_all_books()
    
    print("\n" + "=" * 50)
    print("BORROWING BOOKS")
    print("=" * 50 + "\n")
    
    # Member borrows a book
    member1.borrow_book(book1)
    member1.borrow_book(book2)
    
    # Try to borrow an unavailable book
    member2.borrow_book(book1)  # Should fail
    
    print("\n" + "=" * 50)
    print("MEMBER INFORMATION")
    print("=" * 50 + "\n")
    
    # Display member's borrowed books
    member1.display_borrowed_books()
    member2.display_borrowed_books()
    
    print("\n" + "=" * 50)
    print("RETURNING BOOKS")
    print("=" * 50 + "\n")
    
    # Return a book
    member1.return_book(book1)
    member1.display_borrowed_books()
    
    # Now member2 can borrow it
    member2.borrow_book(book1)
    
    print("\n" + "=" * 50)
    print("SEARCH FUNCTIONALITY")
    print("=" * 50 + "\n")
    
    # Search for books
    library.search_book("George")
    
    print("\n" + "=" * 50)
    print("FINAL LIBRARY STATUS")
    print("=" * 50 + "\n")
    
    # Display all books
    library.display_all_books()
    
    # Display all members
    library.display_all_members()


if __name__ == "__main__":
    main()