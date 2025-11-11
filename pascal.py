N = int(input("Nhập chiều cao N của tam giác Pascal: "))

# In tam giác Pascal
for i in range(N):
    so = 1  # Phần tử đầu mỗi hàng luôn là 1
    for j in range(i + 1):
        print(so, end=" ")
        so = so * (i - j) // (j + 1)  # Công thức tính phần tử kế tiếp
    print()  # Xuống dòng cho hàng tiếp theo
