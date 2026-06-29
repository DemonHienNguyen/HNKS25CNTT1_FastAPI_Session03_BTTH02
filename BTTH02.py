from fastapi import FastAPI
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
    {
        "id": 3,
        "title": "Database System",
        "author": "Lê Minh Huyền",
        "category": "database",
        "year": 2020,
        "is_available": True
    },
    {
        "id": 4,
        "title": "Clean Code",
        "author": "Lê Ánh Linh",
        "category": "programming",
        "year": 2008,
        "is_available": True
    },
    {
        "id": 5,
        "title": "Computer Network",
        "author": "Vũ Hồng Vân",
        "category": "network",
        "year": 2019,
        "is_available": False
    }
]
app = FastAPI()
@app.get("/books/available")
def get_the_available():
    the_data = [the_avaiable for the_avaiable in books if the_avaiable["is_available"]]
    result = "Danh sách sách chưa mượn" if the_data else "Không có sách nào chưa mượn "
    return {result: the_data}
@app.get("/books/borrowed")
def get_the_borrorwed_book():
    the_data = [the_avaiable for the_avaiable in books if not the_avaiable["is_available"]]
    result = "Danh sách sách đã mượn" if the_data else "Không có sách nào mươn"
    return {result: the_data}