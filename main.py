"""
1.endpoint hiện tại có path parameter
2.là status
3.khi gọi biến status nhận giá trị là string
4.vì trong hàm hiện tại không có kiểm tra giá trị mà tham số truyền vào mà chỉ trả về giá trị của toàn bộ list
5. dòng return orders
"""
from fastapi import FastAPI
app = FastAPI()
orders = [
    {"id": 1, "customer_name": "Nguyễn Văn An", "total": 250000, "status": "pending"},
    {"id": 2, "customer_name": "Trần Thị Bình", "total": 500000, "status": "paid"},
    {"id": 3, "customer_name": "Lê Văn Cường", "total": 150000, "status": "cancelled"},
    {"id": 4, "customer_name": "Phạm Thị Dung", "total": 320000, "status": "pending"}
]
@app.get("/orders/status/{status}")
def get_orders_by_status(status: str):
    result = []
    for i in orders:
        if i['status'] == status:
            result.append(i)
    if len(result) == 0:
        return {'message':'Hiện tại không có dữ liệu'}
    return result