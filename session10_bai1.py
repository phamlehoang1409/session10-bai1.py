cart_items = [
    ["P001", "Dien thoai iPhone 15", 1, 25000000],
    ["P002", "Op lung Silicon", 2, 150000]
]

while True:
    print("\n--- SHOPEE CART MANAGEMENT ---")
    print("1. Xem chi tiet gio hang")
    print("2. Them san pham moi/Tang so luong")
    print("3. Cap nhat so luong")
    print("4. Xoa san pham")
    print("5. Thoat")

    choice = input("Chon chuc nang (1-5): ")

    if choice == "1":
        print(f"\n{'ID':<10} {'Ten san pham':<25} {'SL':<5} {'Don gia':<15} {'Thanh tien':<15}")
        total_qty = 0
        total_price = 0
        for item in cart_items:
            subtotal = item[2] * item[3]
            print(f"{item[0]:<10} {item[1]:<25} {item[2]:<5} {item[3]:<15} {subtotal:<15}")
            total_qty += item[2]
            total_price += subtotal
        print("-" * 75)
        print(f"Tong so luong: {total_qty} | Tong tien: {total_price}")

    elif choice == "2":
        pid = input("Nhap ma san pham: ")
        name = input("Nhap ten san pham: ")
        qty_input = input("Nhap so luong: ")
        price_input = input("Nhap don gia: ")

        if qty_input.isdigit() and price_input.isdigit():
            qty = +qty_input
            price = +price_input
            if qty <= 0 or price < 0:
                print("So luong phai > 0 ")
            else:
                found = False
                for item in cart_items:
                    if item[0] == pid:
                        item[2] += qty
                        found = True
                        break
                if not found:
                    cart_items.append([pid, name, qty, price])
                print("Thao tac thanh cong.")
        else:
            print("So luong va don gia phai la so")

    elif choice == "3":
        pid = input("Nhap ma san pham can cap nhat: ")
        qty_input = input("Nhap so luong moi: ")

        if qty_input.isdigit():
            new_qty = +qty_input
            if new_qty <= 0:
                print(" So luong phai lon hon 0")
            else:
                found = False
                for item in cart_items:
                    if item[0] == pid:
                        item[2] = new_qty
                        found = True
                        break
                if not found:
                    print("ma san pham khong ton tai")
                else:
                    print("Cap nhat thanh cong.")
        else:
            print("Loi: So luong phai la so!")

    elif choice == "4":
        pid = input("Nhap ma san pham can xoa: ")
        found_idx = -1
        for i in range(len(cart_items)):
            if cart_items[i][0] == pid:
                found_idx = i
                break

        if found_idx != -1:
            cart_items.pop(found_idx)
            print("Da xoa thanh cong.")
        else:
            print(" Ma san pham khong ton tai trong gio hang.")

    elif choice == "5":
        print("Tam biet!")
        break

    else:
        print("Lua chon khong hop le")