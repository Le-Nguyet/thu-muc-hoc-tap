

# 1️⃣ Kiểm tra phần tử trong set
def kiem_tra_phan_tu(s, x):
    return x in s
# day la comment

# 2️⃣ Hợp, giao và hiệu của hai set
def toan_tu_set(set1, set2):
    hop = set1 | set2          # hoặc set1.union(set2)
    giao = set1 & set2         # hoặc set1.intersection(set2)
    hieu = set1 - set2         # hoặc set1.difference(set2)
    return hop, giao, hieu


# 3️⃣ Loại bỏ phần tử trùng lặp trong danh sách
def loai_bo_trung_lap(lst):
    return set(lst)


# 4️⃣ Kiểm tra set con
def kiem_tra_set_con(set1, set2):
    return set1.issubset(set2)


# ============================================
# CHƯƠNG TRÌNH CHÍNH - KIỂM TRA KẾT QUẢ
# ============================================

# 1. Kiểm tra phần tử trong set
s = {1, 2, 3, 4}
phan_tu = 3
print("1️⃣ Kiểm tra phần tử trong set:", kiem_tra_phan_tu(s, phan_tu))

# 2. Hợp, giao và hiệu của set
set1 = {1, 2, 3}
set2 = {2, 3, 4}
hop, giao, hieu = toan_tu_set(set1, set2)
print("2️⃣ Hợp:", hop)
print("   Giao:", giao)
print("   Hiệu:", hieu)

# 3. Loại bỏ phần tử trùng lặp
lst = [1, 2, 2, 3, 4, 4, 5]
print("3️⃣ Sau khi loại bỏ trùng lặp:", loai_bo_trung_lap(lst))

# 4. Kiểm tra set con
set3 = {1, 2}
set4 = {1, 2, 3, 4}
print("4️⃣ Set1 là tập con của Set2:", kiem_tra_set_con(set3, set4))
