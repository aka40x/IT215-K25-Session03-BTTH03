from fastapi import FastAPI

app = FastAPI(
    title='Thống kê dữ liệu sách trong thư viện',
    description='API quản lý danh sách sách'
)

books = [
  {
    "id": 1,
    "title": "Python Basic",
    "author": "Nguyen Van A",
    "category": "programming",
    "year": 2022,
    "is_available": True
  },
  {
    "id": 2,
    "title": "Web API Design",
    "author": "Tran Van B",
    "category": "web",
    "year": 2021,
    "is_available": False
  },
  {
    "id": 3,
    "title": "Hard",
    "author": "Tran Van B",
    "category": "web",
    "year": 2026,
    "is_available": False
  }
]

@app.get('/books/statistics')
def get_statistic():
    available_books = 0
    borrowed_books = 0
    for i in books:
        if i['is_available'] is True:
            available_books += 1
        else:
            borrowed_books += 1
    return {
        'total_books': len(books),
        'available_books': available_books,
        "borrowed_books": borrowed_books
    }

@app.get("/books/categories")
def get_categories():
    lst = []
    for i in books:
        if i['category'] not in lst:
            lst.append(i['category'])
    return {"categories": lst}

@app.get('/books/latest')
def get_year_max():
    if not books:
        return {
            "message": "No books available"
        }
    max_book = books[0]
    for i in books:
        if max_book['year'] < i['year']:
            max_book = i
    return max_book

@app.get('/books/sort')
def get_sort_book():
    lst = []
    lst = sorted(books, key = lambda x: x['year'])
    return lst[::-1]
    