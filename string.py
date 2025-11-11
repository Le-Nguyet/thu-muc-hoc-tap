
def dem_ky_tu():
    s = input("Nhập chuỗi: ")
    print("Độ dài của chuỗi là:", len(s))

def dem_tu():
    s = input("Nhập chuỗi: ")
    words = s.split()
    print("Số từ trong chuỗi là:", len(words))

def doi_hoa_thuong():
    s = input("Nhập chuỗi: ")
    swapped = s.swapcase()
    print("Chuỗi sau khi đổi:", swapped)

def dao_nguoc():
    s = input("Nhập chuỗi: ")
    reversed_s = s[::-1]
    print("Chuỗi đảo ngược là:", reversed_s)

def kiem_tra_palindrome():
    s = input("Nhập chuỗi: ")
    if s == s[::-1]:
        print("True (Chuỗi là palindrome)")
    else:
        print("False (Chuỗi không phải palindrome)")

def ky_tu_nhieu_nhat():
    s = input("Nhập chuỗi: ")
    if not s:
        print("Chuỗi rỗng!")
        return
    max_char = max(s, key=s.count)
    print(f"Ký tự xuất hiện nhiều nhất là: '{max_char}' (xuất hiện {s.count(max_char)} lần)")

# --- MENU CHÍNH ---
while True:
    print("\n=== MENU BÀI TẬP VỀ CHUỖI ===")
    print("1. Đếm số ký tự trong chuỗi")
    print("2. Đếm số từ trong chuỗi")
    print("3. Chuyển đổi hoa - thường")
    print("4. Đảo ngược chuỗi")
    print("5. Kiểm tra chuỗi Palindrome")
    print("6. Tìm ký tự xuất hiện nhiều nhất")
    print("0. Thoát")
    
    choice = input("Nhập lựa chọn (0-6): ")

    if choice == '1':
        dem_ky_tu()
    elif choice == '2':
        dem_tu()
    elif choice == '3':
        doi_hoa_thuong()
    elif choice == '4':
        dao_nguoc()
    elif choice == '5':
        kiem_tra_palindrome()
    elif choice == '6':
        ky_tu_nhieu_nhat()
    elif choice == '0':
        print("Tạm biệt! 👋")
        break
    else:
        print("Lựa chọn không hợp lệ. Vui lòng nhập lại.")