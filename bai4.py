#1 Input của bài toán

# Dữ liệu đầu vào là danh sách các quyển sách (books):

# books = [
#     {"id": 1, "title": "Python Basic", "quantity": 12},
#     {"id": 2, "title": "FastAPI Beginner", "quantity": 3},
#     {"id": 3, "title": "Clean Code", "quantity": 5},
#     {"id": 4, "title": "Database Design", "quantity": 0},
#     {"id": 5, "title": "Web API Design", "quantity": 20}
# 2. Output mong muốn
# API trả về danh sách các sách có số lượng tồn kho nhỏ hơn hoặc bằng 5.
# Ví dụ:
# [
#     {
#         "id": 2,
#         "title": "FastAPI Beginner",
#         "quantity": 3
#     },
#     {
#         "id": 3,
#         "title": "Clean Code",
#         "quantity": 5
#     },
#     {
#         "id": 4,
#         "title": "Database Design",
#         "quantity": 0
#     }
# ]

# Nếu không có sách nào:
# {
#     "message": "Không có sách nào sắp hết hàng",
#     "data": []
# }
# 3. Điều kiện xác định sách sắp hết hàng
# Một quyển sách được xem là sắp hết hàng khi:
# quantity <= 5
# Ngoài ra cần xử lý:
# Thiếu trường quantity → bỏ qua
# quantity < 0 → dữ liệu không hợp lệ → bỏ qua
# Giải pháp 1
# result = []
# for book in books:
#     if "quantity" not in book:
#         continue

#     if book["quantity"] < 0:
#         continue

#     if book["quantity"] <= 5:
#         result.append(book)
# giải pháp 2: Dùng List Comprehension
# Ví dụ:
# result = [
#     book
#     for book in books
#     if "quantity" in book
#     and book["quantity"] >= 0
#     and book["quantity"] <= 5
# ]
from fastapi import FastAPI
app = FastAPI()
books = [
    {"id": 1, "title": "Python Basic", "quantity": 12},
    {"id": 2, "title": "FastAPI Beginner", "quantity": 3},
    {"id": 3, "title": "Clean Code", "quantity": 5},
    {"id": 4, "title": "Database Design", "quantity": 0},
    {"id": 5, "title": "Web API Design", "quantity": 20},
    {"id": 6, "title": "Java Basic"},
    {"id": 7, "title": "Spring Boot", "quantity": -2}
]
@app.get("/books/low-stock")
def get_low_stock_books():
    low_stock = []
    for book in books:
        if "quantity" not in book:
            continue
        quantity = book["quantity"]
        if quantity < 0:
            continue
        if quantity <= 5:
            low_stock.append(book)
    if not low_stock:
        return {
            "message": "Không có sách nào sắp hết hàng",
            "data": []
        }
    return low_stock