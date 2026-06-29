from fastapi import FastAPI
app = FastAPI()
students = [
    {"id": 1, "name": "An"},
    {"id": 2, "name": "Binh"},
    {"id": 3, "name": "Cuong"},
]
@app.get("/students")
def get_students():
    return students



# Phân tích lỗi
# Endpoint hiện tại trong source code: /student.

# Vì sao gọi GET /students bị lỗi 404?  
# Vì trong code không hề khai báo route /students, chỉ có /student. Khi frontend gọi /students, FastAPI không tìm thấy → báo lỗi 404.

# Vì sao tên endpoint /student chưa phù hợp?  
# /student mang nghĩa số ít, thường dùng để lấy thông tin một sinh viên. Nhưng yêu cầu nghiệp vụ là lấy toàn bộ danh sách sinh viên → phải dùng /students (số nhiều).

# Vì sao dòng return students[0] chưa đúng?  
# Nó chỉ trả về phần tử đầu tiên trong danh sách (sinh viên có id=1). Yêu cầu là trả về toàn bộ danh sách.

# API đúng theo yêu cầu khách hàng nên có đường dẫn là gì?  
# GET /students.