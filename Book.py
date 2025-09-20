# Class: Book
class Book:
    def __init__(self, title: str, author: str, year_published: int):
        self.title = title
        self.author = author
        self.year_published = year_published

    def description(self) -> str:
        """Return a nicely formatted description of the book"""
        return f"'{self.title}' by {self.author} ({self.year_published})"

    def is_classic(self) -> bool:
        """Return True if published more than 50 years ago"""
        from datetime import datetime
        current_year = datetime.now().year
        return (current_year - self.year_published) > 50

# Test the class
book1 = Book("To Kill a Mockingbird", "Harper Lee", 1960)
book2 = Book("The Midnight Library", "Matt Haig", 2020)

print(book1.description(), "| Classic?", book1.is_classic())
print(book2.description(), "| Classic?", book2.is_classic())
