# --- BIẾN TOÀN CỤC ---
inventory_stock = 100
total_revenue = 0.0

# --- CÁC HÀM CHỨC NĂNG ---

def add_stock(amount):
    """
    Cộng thêm số lượng hàng vào kho.
    
    :param amount: int - Số lượng sản phẩm muốn thêm vào (phải > 0)
    """
    global inventory_stock
    inventory_stock += amount
    print(f"Đã nhập thành công: {amount} sản phẩm")
    print(f"Tồn kho hiện tại: {inventory_stock}")


def process_sale(quantity):
    """
    Kiểm tra xem số lượng hàng trong kho có đủ để bán hay không.
    
    :param quantity: int - Số lượng sản phẩm khách muốn mua
    :return: bool - True nếu đủ hàng, False nếu thiếu hàng
    """
    if quantity > inventory_stock:
        print(f"Lỗi: Không đủ hàng trong kho. Tồn kho hiện tại chỉ còn {inventory_stock}.")
        return False
    return True


def calculate_final_price(quantity, price):
    """
    Tính toán chi tiết hóa đơn (Tạm tính, Giảm giá, Thuế VAT, Tổng thanh toán).
    
    :param quantity: int - Số lượng mua
    :param price: float - Đơn giá của một sản phẩm
    :return: tuple - (subtotal, discount_amount, vat_amount, final_total)
    """
    discount = 0.10  # Giảm giá 10%
    vat_rate = 0.08  # Thuế VAT 8%
    
    subtotal = quantity * price
    
    # Tính tiền giảm giá nếu tổng tiền >= 1000
    if subtotal >= 1000:
        discount_amount = subtotal * discount
    else:
        discount_amount = 0.0
        
    after_discount = subtotal - discount_amount
    vat_amount = after_discount * vat_rate
    final_total = after_discount + vat_amount
    
    return subtotal, discount_amount, vat_amount, final_total


def print_report():
    """
    In ra báo cáo tổng quan về tồn kho hiện tại và tổng doanh thu của cửa hàng.
    Hàm này truy cập và hiển thị giá trị của các biến toàn cục.
    """
    print("--- BÁO CÁO KINH DOANH ---")
    print(f"Tồn kho hiện tại: {inventory_stock} sản phẩm")
    print(f"Tổng doanh thu: ${total_revenue:.1f}")


# --- HÀM ĐIỀU KHIỂN CHÍNH ---

def main():
    global inventory_stock, total_revenue
    
    while True:
        try:
            choice = int(input('''
========== TECHSTORE MANAGEMENT SYSTEM ==========
1. Nhập thêm hàng vào kho
2. Bán hàng (Tính toán hóa đơn)
3. Xem báo cáo tổng quan
4. Thoát chương trình
=================================================
Chọn chức năng (1-4): '''))
            
            if choice < 1 or choice > 4:
                print("Vui lòng chọn đúng menu (từ 1 đến 4)!")
                continue

            match choice:
                case 1:
                    print("--- NHẬP HÀNG ---")
                    add_products = int(input("Nhập số lượng hàng hóa muốn thêm: "))
                    
                    # Bẫy số âm
                    if add_products <= 0:
                        print("Dữ liệu nhập vào phải lớn hơn 0.")
                        continue
                        
                    add_stock(add_products)

                case 2:
                    print("--- BÁN HÀNG ---")
                    out_products = int(input("Nhập số lượng mua: "))
                    if out_products <= 0:
                        print("Dữ liệu nhập vào phải lớn hơn 0.")
                        continue
                        
                    # Bước 1: Kiểm tra kho trước khi hỏi giá tiền
                    if not process_sale(out_products):
                        continue  # Quay lại menu chính nếu không đủ hàng
                        
                    price_in_a_product = float(input("Nhập đơn giá ($): "))
                    if price_in_a_product <= 0:
                        print("Dữ liệu nhập vào phải lớn hơn 0.")
                        continue
                    
                    # Bước 2: Tính toán hóa đơn
                    subtotal, discount_amount, vat_amount, final_total = calculate_final_price(
                        out_products, price_in_a_product
                    )
                    
                    # Bước 3: Cập nhật kho, doanh thu và in hóa đơn
                    inventory_stock -= out_products
                    total_revenue += final_total
                    
                    print("-> Hóa đơn chi tiết:")
                    print(f"Số lượng: {out_products} | Đơn giá: ${price_in_a_product:.1f}")
                    print(f"Tạm tính: ${subtotal:.1f}")
                    print(f"Giảm giá (10%): ${discount_amount:.1f}")
                    print(f"Thuế VAT (8%): ${vat_amount:.1f}")
                    print(f"Tổng thanh toán: ${final_total:.1f}")
                    print("Đã bán thành công!")

                case 3:
                    print_report()

                case 4:
                    print("Cảm ơn bạn đã sử dụng hệ thống! Tạm biệt.")
                    break

        except ValueError:
            print("Vui lòng nhập đúng kiểu dữ liệu (Số nguyên cho lựa chọn/số lượng, Số thực cho giá cả)!")

main()