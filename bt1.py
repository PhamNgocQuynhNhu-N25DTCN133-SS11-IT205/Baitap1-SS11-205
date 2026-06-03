# Tuple ban đầu gồm 4 phần tử với chỉ mục (index) từ 0 đến 3:
# Index 0: "SP001" (Mã SP)     | Index 1: "Áo polo nam" (Tên SP)
# Index 2: "Size L" (Kích cỡ)   | Index 3: 299000 (Giá bán)
product_info = ("SP001", "Áo polo nam", "Size L", 299000)

# Ý 1: Lấy mã sản phẩm
# Lỗi cũ dùng index [1] bị sai vì chỉ mục trong Python bắt đầu từ 0.
# Phần tử "SP001" nằm ở vị trí đầu tiên nên phải dùng chỉ mục 0.
product_code = product_info[0]


# Ý 2: Lấy tên sản phẩm
# Lỗi cũ dùng index [2] lấy nhầm sang Kích cỡ ("Size L").
# Phần tử "Áo polo nam" nằm ở vị trí thứ hai nên chỉ mục đúng là 1.
product_name = product_info[1]


# Ý 3: Đếm số lượng thông tin sản phẩm
# Lỗi cũ dùng phương thức .length() gây lỗi vì tuple không có thuộc tính này.
# Để đếm số phần tử của một tuple, ta phải sử dụng hàm len() tích hợp sẵn.
product_length = len(product_info)


# Ý 4: Cập nhật giá bán sản phẩm
# Lỗi cũ dùng `product_info[3] = 279000` bị lỗi vì tuple là kiểu dữ liệu 
# bất biến (immutable) - không cho phép sửa trực tiếp giá trị phần tử.
# Giải pháp: Tạo ra một tuple mới hoàn toàn bằng cách giữ lại 3 phần tử đầu 
# (index 0, 1, 2) và truyền giá trị mới (279000) vào vị trí cuối cùng.
product_info = (product_info[0], product_info[1], product_info[2], 279000)

print("Mã sản phẩm:", product_code)
print("Tên sản phẩm:", product_name)
print("Số lượng thông tin sản phẩm:", product_length)
print("Thông tin sản phẩm sau cập nhật:", product_info)