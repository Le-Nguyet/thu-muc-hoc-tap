
# 1️⃣ Khởi tạo các biến với kiểu dữ liệu khác nhau
x_int = 10
x_float = 3.14
x_str = "Hello"
x_list = [1, 2, 3]

# 2️⃣ In ra màn hình địa chỉ, kiểu dữ liệu và giá trị của biến
print("=== Trước khi thay đổi giá trị ===")
print(f"x_int:  Địa chỉ = {id(x_int)},  Kiểu = {type(x_int)},  Giá trị = {x_int}")
print(f"x_float: Địa chỉ = {id(x_float)}, Kiểu = {type(x_float)}, Giá trị = {x_float}")
print(f"x_str:  Địa chỉ = {id(x_str)},  Kiểu = {type(x_str)},  Giá trị = {x_str}")
print(f"x_list: Địa chỉ = {id(x_list)}, Kiểu = {type(x_list)}, Giá trị = {x_list}")

# 3️⃣ Thay đổi giá trị các biến
x_int = 20
x_float = 6.28
x_str = "World"
x_list.append(4)   # Cập nhật giá trị list bằng phương thức append (không tạo list mới)

# 4️⃣ In lại địa chỉ và giá trị sau khi thay đổi
print("\n=== Sau khi thay đổi giá trị ===")
print(f"x_int:  Địa chỉ = {id(x_int)},  Kiểu = {type(x_int)},  Giá trị = {x_int}")
print(f"x_float: Địa chỉ = {id(x_float)}, Kiểu = {type(x_float)}, Giá trị = {x_float}")
print(f"x_str:  Địa chỉ = {id(x_str)},  Kiểu = {type(x_str)},  Giá trị = {x_str}")
print(f"x_list: Địa chỉ = {id(x_list)}, Kiểu = {type(x_list)}, Giá trị = {x_list}")
