from fastapi import FastAPI
app = FastAPI()
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import Optional

app = FastAPI()

# MODEL
class Book(BaseModel):
    id: int
    title: str = Field(..., min_length=2)
    author: str
    price: float = Field(..., gt=0)
    available: bool = True

#  DATABASE
books = []
borrowed = []

#  Q1 
@app.get("/")
def home():
    return {"message": "Library API Running"}

#  Q2 
@app.get("/books")
def get_books():
    return books

# Q3
@app.get("/books/{book_id}")
def get_book(book_id: int):
    for book in books:
        if book.id == book_id:
            return book
    raise HTTPException(status_code=404, detail="Book not found")

#  Q4 
def count_books():
    return {"total_books": len(books)}

#  Q5 
@app.post("/books")
def add_book(book: Book):
    books.append(book)
    return {"message": "Book added successfully", "book": book}

#  Q6
@app.get("/search")
def search_book(title: Optional[str] = None):
    if title:
        return [b for b in books if title.lower() in b.title.lower()]
    return []

# - Q7 
@app.put("/books/{book_id}")
def update_book(book_id: int, updated: Book):
    for i, book in enumerate(books):
        if book.id == book_id:
            books[i] = updated
            return {"message": "Book updated"}
    raise HTTPException(status_code=404, detail="Book not found")

# Q8 
@app.delete("/books/{book_id}")
def delete_book(book_id: int):
    for book in books:
        if book.id == book_id:
            books.remove(book)
            return {"message": "Book deleted"}
    raise HTTPException(status_code=404, detail="Book not found")

#  Q9 
@app.post("/borrow/{book_id}")
def borrow_book(book_id: int):
    for book in books:
        if book.id == book_id:
            if book.available:
                book.available = False
                borrowed.append(book)
                return {"message": "Book borrowed"}
            else:
                raise HTTPException(status_code=400, detail="Not available")
    raise HTTPException(status_code=404, detail="Book not found")

#  Q10 
@app.post("/return/{book_id}")
def return_book(book_id: int):
    for book in borrowed:
        if book.id == book_id:
            book.available = True
            borrowed.remove(book)
            return {"message": "Book returned"}
    raise HTTPException(status_code=404, detail="Book not found")

#  Q11 
@app.get("/sorted")
def sort_books():
    return sorted(books, key=lambda x: x.price)

#  Q12 
@app.get("/pagination")
def paginate(skip: int = 0, limit: int = 1):
    return books[skip: skip + limit]

# Q13 
@app.get("/available")
def available_books():
    return [b for b in books if b.available]

#  Q14 
@app.get("/unavailable")
def unavailable_books():
    return [b for b in books if not b.available]

#  Q15 
@app.get("/borrowed")
def borrowed_books():
    return borrowed

#  Q16 
@app.get("/first")
def first_book():
    if books:
        return books[0]
    return {"message": "No books"}

# Q17 
@app.get("/last")
def last_book():
    if books:
        return books[-1]
    return {"message": "No books"}

# Q18
@app.get("/expensive")
def expensive_book():
    if books:
        return max(books, key=lambda x: x.price)
    return {"message": "No books"}

#  Q19 
@app.get("/cheapest")
def cheapest_book():
    if books:
        return min(books, key=lambda x: x.price)
    return {"message": "No books"}

#  Q20 
@app.get("/all_titles")
def all_titles():
    return [b.title for b in books]