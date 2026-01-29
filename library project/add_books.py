from libapp.models import book

# Add sample books
books_data = [
    {"title": "To Kill a Mockingbird", "author": "Harper Lee", "published_date": "1960-07-11", "isbn": "9780061120084", "pages": 324},
    {"title": "1984", "author": "George Orwell", "published_date": "1949-06-08", "isbn": "9780451524935", "pages": 328},
    {"title": "Pride and Prejudice", "author": "Jane Austen", "published_date": "1813-01-28", "isbn": "9780141439518", "pages": 432},
    {"title": "The Great Gatsby", "author": "F. Scott Fitzgerald", "published_date": "1925-04-10", "isbn": "9780743273565", "pages": 180},
    {"title": "The Catcher in the Rye", "author": "J.D. Salinger", "published_date": "1951-07-16", "isbn": "9780316769174", "pages": 277},
    {"title": "Wuthering Heights", "author": "Emily Brontë", "published_date": "1847-12-19", "isbn": "9780141439556", "pages": 352},
    {"title": "Jane Eyre", "author": "Charlotte Brontë", "published_date": "1847-10-16", "isbn": "9780141441146", "pages": 624},
    {"title": "The Hobbit", "author": "J.R.R. Tolkien", "published_date": "1937-09-21", "isbn": "9780547928227", "pages": 320},
    {"title": "Harry Potter and the Sorcerer's Stone", "author": "J.K. Rowling", "published_date": "1998-06-26", "isbn": "9780439136963", "pages": 309},
    {"title": "The Lord of the Rings", "author": "J.R.R. Tolkien", "published_date": "1954-07-29", "isbn": "9780544003415", "pages": 1216},
]

for book_data in books_data:
    book.objects.create(**book_data)

print(f"Successfully added {len(books_data)} books to the library!")
