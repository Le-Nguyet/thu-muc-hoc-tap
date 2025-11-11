# Nhập số tiền ban đầu
value = float(input("Nhập số tiền ban đầu (VND): "))

# Lãi suất 5% mỗi năm
lai_suat = 0.05

# Mục tiêu là hơn 5 tỷ
muc_tieu = 5_000_000_000

nam = 0

# Tính lãi kép hằng năm
while value <= muc_tieu:
    value += value * lai_suat
    nam += 1

print(f"Sau {nam} năm, bạn sẽ có số tiền hơn 5 tỷ VND.")
print(f"Số tiền lúc đó là: {value:,.0f} VND")
