from fastapi import FastAPI, Path, Query, HTTPException
from pydantic import BaseModel, Field
from typing import Optional
from starlette import status

app = FastAPI()

class Book:
    id: int
    title: str
    author: str
    description: str
    rating: int
    published_date: int

    def __init__(self, id, title, author, description, rating, published_date=None):
        self.id = id
        self.title = title
        self.author = author
        self.description = description
        self.rating = rating
        self.published_date = published_date

BOOKS = [
    Book(1, 'Computer Science Pro', 'codingwithroby', 'A very nice book!', 5),
    Book(2, 'Be Fast with FastAPI', 'codingwithroby', 'A great book!', 5),
    Book(3, 'Master Endpoints', 'codingwithroby', 'A awesome book!', 5),
    Book(4, 'HP1', 'Author 1', 'Book Description', 2, 2019),
    Book(5, 'HP2', 'Author 2', 'Book Description', 3, 2018),
    Book(6, 'HP3', 'Author 3', 'Book Description', 1, 2018)
]

class BookRequest(BaseModel):
    id: Optional[int] = Field(description="Not needed on create", default=None)
    title: str = Field(min_length=3)
    author: str = Field(min_length=1, max_length=50)
    description: str = Field(min_length=1, max_length=100)
    rating: int = Field(gt=0, lt=6)
    published_date: Optional[int] = Field(gt=1999, lt=2040)

    model_config = {
        "json_schema_extra": {
            "example": {
                "title": "Book Title",
                "author": "Book Author",
                "description": "A description for the book",
                "rating": 5,
                "published_date": 2020
            }
        }
    }

@app.get("/books", status_code=status.HTTP_200_OK)
async def get_all_books():
    return BOOKS

@app.get("/books/date/", status_code=status.HTTP_200_OK)
async def get_books_by_published_date(published_date: int = Query(gt=1999, lt=2040)):
    books_to_return = []
    for book in BOOKS:
        if book.published_date == published_date:
            books_to_return.append(book)
    return books_to_return

@app.get("/books/{book_id}", status_code=status.HTTP_200_OK)
async def get_book(book_id: int = Path(gt=0)):
    for book in BOOKS:
        if book.id == book_id:
            return book

    raise HTTPException(status_code=404, detail="Item not found")

@app.get("/books/", status_code=status.HTTP_200_OK)
async def get_book_by_rating(rating: int = Query(gt=0, lt=6)):
    books_with_rating = []
    for book in BOOKS:
        if book.rating == rating:
            books_with_rating.append(book)
    return books_with_rating

@app.post("/create_book", status_code=status.HTTP_201_CREATED)
async def create_book(book: BookRequest):
    new_book = Book(**book.model_dump())
    BOOKS.append(get_book_id(new_book))

def get_book_id(book):
    book.id = BOOKS[-1].id + 1 if len(BOOKS) != 0 else 1
    return book

@app.put("/books/update_book", status_code=status.HTTP_204_NO_CONTENT)
async def update_book(book_id: int): 
    book_found = False
    for i in range(len(BOOKS)):
        if BOOKS[i].id == book.id:
            BOOKS[i] = book
            book_found = True
    if not book_found:
        raise HTTPException(status_code=404, detail="Item not found")

@app.delete("/books/{book_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_book(book_id: int = Path(gt=0)):
    book_found = False
    for i in range(len(BOOKS)):
        if BOOKS[i].id == book_id:
            BOOKS.pop(i)
            book_found = True
            break
    if not book_found:
        raise HTTPException(status_code=404, detail="Item not found")

