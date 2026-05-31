"""
Input
    Người dùng nhập lựa chọn menu (str)
    Người dùng nhập mã sản phẩm (str)
    Người dùng nhập số lượng mua (str)
    Người dùng nhập số lượng nhập thêm (str)
Output
        Hiển thị danh sách sản phẩm
        Hiển thị trạng thái tồn kho
        Hiển thị thông báo bán hàng thành công hoặc lỗi
        Hiển thị thông báo nhập kho thành công hoặc lỗi
        Hiển thị doanh thu từng sản phẩm
        Hiển thị tổng doanh thu
        Hiển thị sản phẩm bán chạy nhất
        Hiển thị thông báo thoát chương trình
Khởi tạo product_list
Lặp vô hạn:
    Hiển thị menu
    Nhập lựa chọn
    Nếu lựa chọn = 1:
        Hiển thị danh sách sản phẩm
    Nếu lựa chọn = 2:
        Nhập mã sản phẩm
        Chuẩn hóa mã
        Kiểm tra sản phẩm tồn tại
        Nếu không tồn tại:
            Thông báo lỗi
        Ngược lại:
            Nhập số lượng mua
            Kiểm tra hợp lệ
            Nếu vượt tồn kho:
                Báo lỗi
            Ngược lại:
                Cập nhật kho
                Tính tiền
    Nếu lựa chọn = 3:
        Nhập mã sản phẩm
        Chuẩn hóa mã
        Kiểm tra tồn tại
        Nếu hợp lệ:
            Nhập số lượng
            Cập nhật kho
    Nếu lựa chọn = 4:
        Tính doanh thu
        Hiển thị báo cáo
    Nếu lựa chọn = 5:
        Thoát chương trình
    Ngược lại:
        Báo lựa chọn không hợp lệ
"""
product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20,
        "sold": 5
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 8,
        "sold": 3
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 3,
        "sold": 7
    }
]

while True:
    print("\n===== HỆ THỐNG VẬN HÀNH CỬA HÀNG YODY =====")
    print("1. Hiển thị sản phẩm")
    print("2. Bán sản phẩm")
    print("3. Nhập thêm hàng")
    print("4. Xem doanh thu")
    print("5. Thoát")
    choice = input("Nhập lựa chọn: ")
    if choice == "1":
        if len(product_list) == 0:
            print("Danh sách sản phẩm trống")
        else:
            for index, product in enumerate(product_list, start=1):

                if product["quantity"] == 0:
                    status = "Hết hàng"
                else:
                    if product["quantity"] <= 5:
                        status = "Sắp hết hàng"
                    else:
                        status = "Còn hàng"
                print(
                    f"{index}. "
                    f"{product['product_id']} | "
                    f"{product['product_name']} | "
                    f"Giá: {product['price']} | "
                    f"Tồn kho: {product['quantity']} | "
                    f"Đã bán: {product['sold']} | "
                    f"{status}"
                )
    if choice == "2":
        product_id = input("Nhập mã sản phẩm: ").strip().upper()
        found = False
        for product in product_list:
            if product["product_id"] == product_id:
                found = True
                quantity_buy = input("Nhập số lượng mua: ")
                if quantity_buy.isdigit():
                    quantity_buy = int(quantity_buy)
                    if quantity_buy > 0:
                        if quantity_buy <= product["quantity"]:
                            product["quantity"] -= quantity_buy
                            product["sold"] += quantity_buy
                            total = quantity_buy * product["price"]
                            print(f"Thanh toán: {total}")
                        else:
                            print("Số lượng trong kho không đủ")
                    else:
                        print("Số lượng mua không hợp lệ")
                else:
                    print("Số lượng mua không hợp lệ")
            if found == False:
                print("Không tìm thấy sản phẩm")
        if choice == "3":
            product_id = input("Nhập mã sản phẩm: ").strip().upper()
            found = False
            for product in product_list:
                if product["product_id"] == product_id:
                    found = True
                    quantity_add = input("Nhập số lượng thêm: ")
                    if quantity_add.isdigit():
                        quantity_add = int(quantity_add)
                        if quantity_add > 0:
                            product["quantity"] += quantity_add
                            print("Nhập hàng thành công")
                        else:
                            print("Số lượng nhập không hợp lệ")
                    else:
                        print("Số lượng nhập không hợp lệ")
                if found == False:
                    print("Không tìm thấy sản phẩm")
        if choice == "4":
            total_revenue = 0
            best_product = ""
            max_sold = 0
            print("\n===== BÁO CÁO DOANH THU =====")
            for product in product_list:
                revenue = product["price"] * product["sold"]
                total_revenue += revenue
                print(
                    f"{product['product_name']} | "
                    f"Đã bán: {product['sold']} | "
                    f"Doanh thu: {revenue}"
                    )
                if product["sold"] > max_sold:
                    max_sold = product["sold"]
                    best_product = product["product_name"]
                    print(f"Tổng doanh thu: {total_revenue}")
                    print(f"Bán chạy nhất: {best_product}")
            if choice == "5":
                print("Thoát chương trình")
                break
            else:
                print("Lựa chọn không hợp lệ")