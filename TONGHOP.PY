def hs_cao_nhat(ds):
    cao_nhat = None
    max_dtb = 0
    for hs in ds:
        dtb = sum(hs["diem"].values()) / len(hs["diem"])
        if dtb > max_dtb:
            cao_nhat = hs["ten"]
            max_dtb = dtb
    return cao_nhat, max_dtb

lop = [
    {"ten": "An", "diem": {"Toán": 8, "Anh": 9, "Văn": 7.5}},
    {"ten": "Bình", "diem": {"Toán": 9.5, "Anh": 10, "Văn": 9}},
]

ten, dtb = hs_cao_nhat(lop)
print(f"Học sinh giỏi nhất là {ten} ({dtb:.2f})")
