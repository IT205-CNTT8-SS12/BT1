cart_items = [
    {"product_id": "P001", "product_name": "Điện thoại iPhone 15", "quantity": 1, "price": 25000000},
    {"product_id": "P002", "product_name": "Laptop Dell XPS 13", "quantity": 4, "price": 300000},
    {"product_id": "P003", "product_name": "Tai nghe Sony WH-1000XM4", "quantity": 2, "price": 7000000},
    {"product_id": "P004", "product_name": "Bàn phím cơ Logitech G Pro", "quantity": 1, "price": 2000000},
    {"product_id": "P005", "product_name": "ốp lưng điện thoại silicon", "quantity": 10, "price": 500000}
]

while True:
    choice = input("""
    ======= SHOPEE CART MANAGEMENT SYSTEM =======
    1. Xem chi tiết giỏ hàng & Tính tổng tiền
    2. Thêm sản phẩm mới / Cộng dồn số lượng
    3. Cập nhật số lượng của sản phẩm
    4. Xoá sản phẩm khỏi giỏ hàng
    5. Thoát chương trình
    =============================================
    Vui lòng chọn chức năng (1-5): """)
    
    if choice == "5":
        print("Thoát chương trình!!! Cảm ơn bạn đã sử dụng dịch vụ.")
        break
        
    elif choice == "1":
        print("\n===== CHI TIẾT GIỎ HÀNG =====")
        if not cart_items:
            print("Giỏ hàng hiện đang trống.")
        else:
            # Định dạng tiêu đề bảng bằng f-string căn lề cố định
            header = f"{'STT':<4}| {'Mã SP':<6}| {'Tên Sản Phẩm':<27}| {'SL':<4}| {'Đơn Giá':<14}| {'Thành Tiền':<14}"
            print(header)
            print("-" * len(header))

            count = 0
            total_amount = 0

            for index, item in enumerate(cart_items, start=1):
                # SỬA LỖI: Truy cập bằng Key của Dictionary thay vì unpack bừa bãi
                product_id = item["product_id"]
                product_name = item["product_name"]
                quantity = item["quantity"]
                price = item["price"]
                
                item_total = quantity * price
                count += quantity
                total_amount += item_total
                
                # In ra từng dòng sản phẩm căn chỉnh thẳng hàng với tiêu đề
                print(f"{index:<4}| {product_id:<6}| {product_name:<27}| {quantity:>4}| {price:>12,}đ | {item_total:>12,}đ")

            print("-" * len(header))
            print(f" => Tổng số lượng sản phẩm trong giỏ: {count}")
            print(f" => TỔNG TIỀN THANH TOÁN: {total_amount:,}đ\n")
            
    elif choice == "2":
        print("\n--- THÊM SẢN PHẨM MỚI / CỘNG DỒN SỐ LƯỢNG ---")
        new_product_id = input("Nhập mã sản phẩm: ").strip()
        new_product_name = input("Nhập tên sản phẩm: ").strip()
        new_quantity = input("Nhập số lượng: ").strip()
        new_price = input("Nhập đơn giá: ").strip()
        
        # Bẫy dữ liệu trống
        if not new_product_id or not new_product_name or not new_quantity or not new_price:
            print("Lỗi: Không được để trống bất kỳ trường thông tin nào!")
            continue
            
        # Bẫy dữ liệu số lượng
        if not new_quantity.isdigit() or int(new_quantity) <= 0:
            print("Lỗi: Số lượng phải là một số nguyên dương (> 0)!")
            continue
            
        # Bẫy dữ liệu đơn giá
        try:
            price_val = int(new_price)
            if price_val < 0:
                print("Lỗi: Đơn giá không được âm (< 0)!")
                continue
        except ValueError:
            print("Lỗi: Đơn giá phải là một số nguyên hợp lệ!")
            continue

        new_quantity = int(new_quantity)
        is_exit = False
        
        # SỬA LỖI: Kiểm tra trùng mã dựa trên Key của Dictionary
        for item in cart_items:
            if item["product_id"] == new_product_id:
                item["quantity"] += new_quantity
                is_exit = True
                print(f"Đã cộng dồn {new_quantity} vào sản phẩm {new_product_id}. Số lượng mới: {item['quantity']}")
                break

        # SỬA LỖI: Thêm một Dictionary mới đồng nhất cấu trúc dữ liệu
        if not is_exit:
            new_item = {
                "product_id": new_product_id,
                "product_name": new_product_name,
                "quantity": new_quantity,
                "price": price_val
            }
            cart_items.append(new_item)
            print(f"Đã thêm sản phẩm {new_product_id} vào giỏ hàng thành công.")

    elif choice == "3":
        print("\n--- CẬP NHẬT SỐ LƯỢNG SẢN PHẨM ---")
        update_product_id = input("Nhập mã sản phẩm cần cập nhật: ").strip()
        
        if not update_product_id:
            print("Mã sản phẩm không được để trống!")
            continue
            
        is_exit = False
        for item in cart_items:
            # SỬA LỖI: So sánh bằng Key
            if item["product_id"] == update_product_id:
                is_exit = True
                print(f"Sản phẩm tìm thấy: {item['product_name']} | Số lượng hiện tại: {item['quantity']}")
                new_quantity = input("Nhập số lượng mới: ").strip()
                
                if not new_quantity:
                    print("Số lượng không được để trống!")
                    break
                if not new_quantity.isdigit() or int(new_quantity) <= 0:
                    print("Số lượng phải là một số nguyên dương (> 0)!")
                    break
                    
                item["quantity"] = int(new_quantity)
                print(f"Đã cập nhật số lượng sản phẩm {update_product_id} thành công. Số lượng mới: {item['quantity']}")
                break
                
        if not is_exit:
            print(f"Mã sản phẩm không tồn tại trong giỏ hàng.") 

    elif choice == "4":
        print("\n--- XÓA SẢN PHẨM KHỎI GIỎ HÀNG ---")
        delete_product_id = input("Nhập mã sản phẩm cần xóa: ").strip()
        
        if not delete_product_id:
            print("Mã sản phẩm không được để trống!")
            continue
            
        is_exit = False
        for item in cart_items:
            # SỬA LỖI: So sánh bằng Key
            if item["product_id"] == delete_product_id:
                is_exit = True
                cart_items.remove(item)
                print(f"Đã xoá sản phẩm {delete_product_id} khỏi giỏ hàng thành công.")
                break
                
        if not is_exit:
            print(f"Mã sản phẩm không tồn tại trong giỏ hàng.")
            
    else:
        print("Lựa chọn không hợp lệ! Vui lòng chọn từ 1 đến 5.")