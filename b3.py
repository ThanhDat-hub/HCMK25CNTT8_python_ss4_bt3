quantity = int(input("Nhập số lượng hóa đơn trong ca: "))
bill = int(input("Nhập giá trị hóa đơn thứ 1: "))

max_bill = bill
min_bill = bill
for i in range(2, quantity + 1):
    bill = int(input(f"Nhập giá trị hóa đơn thứ {i}: "))

    if bill > max_bill:
        max_bill = bill

    if bill < min_bill:
        min_bill = bill
        
print("\n--- KẾT QUẢ KIỂM TOÁN CA RIKKEI STORE ---")
print("Hóa đơn có giá trị cao nhất:", max_bill, "VND")
print("Hóa đơn có giá trị thấp nhất:", min_bill, "VND")