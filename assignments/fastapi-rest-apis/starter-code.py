from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel

app = FastAPI(title="Mergington Library API")


class Book(BaseModel):
    title: str
    author: str
    year: int


books = [
    {"id": 1, "title": "Python Crash Course", "author": "Eric Matthes", "year": 2019}
]


@app.get("/books")
def get_books():
    # TODO: Return all books.
    pass


@app.post("/books", status_code=status.HTTP_201_CREATED)
def create_book(book: Book):
    # TODO: Add the book to the list and return it.
    pass


@app.get("/books/{book_id}")
def get_book(book_id: int):
    # TODO: Find and return the book, or raise HTTPException with status 404.
    pass


@app.put("/books/{book_id}")
def update_book(book_id: int, book: Book):
    # TODO: Replace the matching book and return it.
    pass


@app.delete("/books/{book_id}")
def delete_book(book_id: int):
    # TODO: Remove the matching book and return a success message.
    pass
