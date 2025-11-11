
# 1️⃣ Truy cập phần tử trong tuple
print("Bài 1: Truy cập phần tử trong tuple")
tuple_1 = (1, 2, 3, 4)
print("Tuple:", tuple_1)
print("Các phần tử trong tuple:")
for item in tuple_1:
    print(item, end=" ")
print("\n" + "-"*30)

# 2️⃣ Chuyển tuple thành list và ngược lại
print("Bài 2: Chuyển tuple thành list và ngược lại")
tuple_2 = (10, 20, 30)
list_from_tuple = list(tuple_2)
print("Tuple ban đầu:", tuple_2)
print("Sau khi chuyển thành list:", list_from_tuple)
tuple_from_list = tuple(list_from_tuple)
print("Chuyển lại thành tuple:", tuple_from_list)
print("-"*30)

# 3️⃣ Gộp hai tuple lại với nhau
print("Bài 3: Gộp hai tuple")
tuple_a = (1, 2, 3)
tuple_b = (4, 5, 6)
merged_tuple = tuple_a + tuple_b
print("Tuple 1:", tuple_a)
print("Tuple 2:", tuple_b)
print("Kết quả gộp:", merged_tuple)
print("-"*30)

# 4️⃣ Đếm số lần xuất hiện trong tuple
print("Bài 4: Đếm số lần xuất hiện trong tuple")
tuple_4 = (1, 2, 1, 3, 1)
element = 1
count = tuple_4.count(element)
print("Tuple:", tuple_4)
print(f"Phần tử '{element}' xuất hiện {count} lần")
print("-"*30)