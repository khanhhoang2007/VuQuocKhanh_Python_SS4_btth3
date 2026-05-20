total = int(input("Nhập số lượng hóa đơn trong ca: "))
max_price = 0
min_price = 0
for i in range(1,total + 1):
    price = float(input(f"Nhập giá trị hóa đơn {i}: "))

    if i == 1:
        max_price = price
        min_price = price

    if price > max_price:
        max_price = price

    if price < min_price:
        min_price = price

print("---KẾT QUẢ KIỂM TOÁN CA RIKKEI STORE---")

print(f"Hóa đơn cao nhất: {max_price:,.0f} VNĐ")
print(f"Hóa đơn thấp nhất: {min_price:,.0f} VNĐ")