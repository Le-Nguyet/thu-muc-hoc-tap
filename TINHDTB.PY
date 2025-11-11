def tinh_dtb(diem):
    return sum(diem) / len(diem)

for i in range(3):
    print(f"\nHọc sinh {i+1}:")
    ds = []
    for mon in ["Toán", "Văn", "Anh"]:
        ds.append(float(input(f"Nhập điểm {mon}: ")))
    print("Điểm trung bình:", round(tinh_dtb(ds), 2))
