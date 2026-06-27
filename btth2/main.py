from fastapi import FastAPI

app = FastAPI()

books = [
    {
        "id": 1,
        "title": "Python Basic",
        "author": "Lê Minh Thu",
        "category": "programming",
        "year": 2022,
        "is_available": True
    },
    {
        "id": 2,
        "title": "Web API Design",
        "author": "Phạm Lan Hồng",
        "category": "web",
        "year": 2021,
        "is_available": False
    },
]

@app.get("/books")
def get_all_books():
    return books

@app.get("/books/available")
def get_available_books():
    result = []
    for book in books:
        if book["is_available"] == True:
            result.append(book)
    return result

@app.get("/books/borrowed")
def get_borrowed_books():
    result = []
    for book in books:
        if book["is_available"] == False:
            result.append(book)
    return result