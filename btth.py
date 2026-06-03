# 1. Phân tích thiết kế
# Biến Global
# Được khai báo ngoài tất cả các hàm:
# inventory_stock = 100
# total_revenue = 0.0
# Ý nghĩa:
# inventory_stock: lưu số lượng sản phẩm hiện có trong kho.
# total_revenue: lưu tổng doanh thu của cửa hàng.
# Các hàm muốn thay đổi giá trị của hai biến này phải dùng từ khóa global.
# Biến Local
# Chỉ tồn tại bên trong hàm:
# Ví dụ trong calculate_final_price():
# subtotal
# discount
# amount_after_discount
# vat
# final_total
# Các biến này chỉ phục vụ tính toán hóa đơn và sẽ bị hủy sau khi hàm kết thúc.
# Luồng hoạt động
# Nhập hàng
# Người dùng nhập số lượng
# add_stock(amount)
# inventory_stock tăng lên
# Bán hàng
# Người dùng nhập số lượng + đơn giá
# process_sale(quantity)
# Kiểm tra tồn kho
# Nếu không đủ:
#     Báo lỗi
# Nếu đủ:
# calculate_final_price()
# Tính giảm giá + VAT
# return final_total
# Trừ kho
# Cộng doanh thu
inventory_stock = 100
total_revenue = 0.0


def add_stock(amount):
    """
    Thêm hàng vào kho.

    Parameters:
        amount (int): Số lượng sản phẩm cần nhập thêm.

    Returns:
        None
    """
    global inventory_stock

    inventory_stock += amount

    print(f"Đã nhập thành công {amount} sản phẩm.")
    print(f"Tồn kho hiện tại: {inventory_stock}")


def calculate_final_price(quantity, price):
    """
    Tính tổng tiền cuối cùng của hóa đơn.

    Parameters:
        quantity (int): Số lượng mua.
        price (float): Đơn giá sản phẩm.

    Returns:
        tuple:
            subtotal (float)
            discount (float)
            vat (float)
            final_total (float)
    """

    subtotal = quantity * price

    discount = 0

    if subtotal >= 1000:
        discount = subtotal * 0.1

    amount_after_discount = subtotal - discount

    vat = amount_after_discount * 0.08

    final_total = amount_after_discount + vat

    return subtotal, discount, vat, final_total


def process_sale(quantity):
    """
    Kiểm tra kho trước khi bán.

    Parameters:
        quantity (int): Số lượng khách muốn mua.

    Returns:
        bool
    """

    if quantity > inventory_stock:
        print(
            f"Lỗi: Không đủ hàng trong kho. "
            f"Tồn kho hiện tại chỉ còn {inventory_stock}."
        )
        return False

    return True


def print_report():
    """
    In báo cáo tổng quan của cửa hàng.

    Hiển thị:
    - Số lượng hàng tồn kho hiện tại.
    - Tổng doanh thu đã ghi nhận.
    """

    print("\n--- BÁO CÁO KINH DOANH ---")
    print(f"Tồn kho hiện tại: {inventory_stock} sản phẩm")
    print(f"Tổng doanh thu: ${total_revenue}")


def main():
    global inventory_stock
    global total_revenue

    while True:
        print("\n========== TECHSTORE MANAGEMENT SYSTEM ==========")
        print("1. Nhập thêm hàng vào kho")
        print("2. Bán hàng (Tính toán hóa đơn)")
        print("3. Xem báo cáo tổng quan")
        print("4. Thoát chương trình")
        print("=================================================")

        choice = input("Chọn chức năng (1-4): ")

        if choice == "1":
            print("\n--- NHẬP HÀNG ---")

            try:
                amount = int(input("Nhập số lượng sản phẩm muốn thêm: "))

                if amount <= 0:
                    print("Dữ liệu nhập vào phải lớn hơn 0.")
                    continue

                add_stock(amount)

            except ValueError:
                print("Vui lòng nhập dữ liệu số hợp lệ.")

        elif choice == "2":
            print("\n--- BÁN HÀNG ---")

            try:
                quantity = int(input("Nhập số lượng mua: "))
                price = float(input("Nhập đơn giá ($): "))

                if quantity <= 0 or price <= 0:
                    print("Dữ liệu nhập vào phải lớn hơn 0.")
                    continue

                if not process_sale(quantity):
                    continue

                subtotal, discount, vat, final_total = calculate_final_price(
                    quantity, price
                )

                inventory_stock -= quantity
                total_revenue += final_total

                print("\n-> Hóa đơn chi tiết:")
                print(f"Số lượng: {quantity} | " f"Đơn giá: ${price}")
                print(f"Tạm tính: ${subtotal}")
                print(f"Giảm giá (10%): ${discount}")
                print(f"Thuế VAT (8%): ${vat}")
                print(f"Tổng thanh toán: ${final_total}")
                print("Đã bán thành công!")

            except ValueError:
                print("Vui lòng nhập dữ liệu số hợp lệ.")

        elif choice == "3":
            print_report()

        elif choice == "4":
            print("Đang lưu dữ liệu...")
            print("Thoát chương trình.")
            break

        else:
            print("Lựa chọn không hợp lệ.")


main()