class MenuItem:
    service_charge = 0.0

    def __init__(self, item_id, item_name, base_price):
        self.item_id = item_id
        self.item_name = item_name
        self.__base_price = base_price
        self.__is_available = True

    @property
    def base_price(self):
        return self.__base_price

    @base_price.setter
    def base_price(self, new_price):
        if not isinstance(new_price, (int, float)) or new_price <= 0:
            print("Giá đồ uống phải lớn hơn 0!")
            print("Giá cũ được giữ nguyên.")
            return
        self.__base_price = new_price

    @property
    def is_available(self):
        return self.__is_available

    def toggle_availability(self):
        self.__is_available = not self.__is_available

    def calculate_selling_price(self):
        return int(self.__base_price + self.__base_price * MenuItem.service_charge)

    @classmethod
    def update_service_charge(cls, new_rate):
        if new_rate < 0:
            print("Phụ phí không hợp lệ!")
            return False
        cls.service_charge = new_rate
        return True

    @staticmethod
    def is_valid_item_id(item_code):
        return len(item_code) == 4 and item_code[:2].isalpha() and item_code[:2].isupper() and item_code[2:].isdigit()

menu_db = [
    MenuItem("CF01", "Cà Phê Đen", 30000),
    MenuItem("CF02", "Bạc Xỉu", 45000),
    MenuItem("TE01", "Trà Đào Cam Sả", 50000)
]

def display_menu():
    if not menu_db:
        print("MENU hiện đang trống!")
        return
    print("\n--- THỰC ĐƠN RIKKEI COFFEE ---")
    for index, item in enumerate(menu_db, start=1):
        status = "Đang bán" if item.is_available else "Hết hàng"
        print(f"{index}. Mã: {item.item_id} | Tên: {item.item_name} | Trạng thái: {status} | Giá niêm yết: {item.calculate_selling_price():,} VNĐ")

def add_item():
    print("\n--- THÊM MÓN MỚI VÀO MENU ---")
    add_id = input("Nhập mã món: ").strip()
    if not MenuItem.is_valid_item_id(add_id):
        print("Mã món không hợp lệ!")
        print("Mã món phải gồm 2 chữ cái in hoa và 2 chữ số. Ví dụ: CF01.")
        return
    for item in menu_db:
        if item.item_id == add_id:
            print("Mã món đã tồn tại!")
            return
    item_name = input("Nhập tên món: ").strip()
    base_price = float(input("Nhập giá gốc: "))
    if base_price <= 0:
        print("Giá đồ uống phải lớn hơn 0!")
        return
    new_item = MenuItem(add_id, item_name.title(), base_price)
    menu_db.append(new_item)
    print("Thêm món mới thành công!")

def update_status():
    print("\n--- CẬP NHẬT TRẠNG THÁI MÓN ---")
    update_id = input("Nhập mã món cần cập nhật: ").strip().upper()
    for item in menu_db:
        if item.item_id == update_id:
            item.toggle_availability()
            status = ("ĐANG BÁN" if item.is_available else "HẾT HÀNG")
            print(f">> Đã cập nhật {item.item_name} thành {status}!")
            return
    print("Không tìm thấy món!")

def update_price():
    print("\n--- ĐIỀU CHỈNH GIÁ GỐC CỦA MÓN ---")
    update_price_id = input("Nhập mã món cần đổi giá: ").strip().upper()
    for item in menu_db:
        if item.item_id == update_price_id:
            new_price = float(input("Nhập giá tiền mới: "))
            item.base_price = new_price
            if new_price > 0:
                print("Cập nhật giá gốc thành công!")
            return
    print("Không tìm thấy món!")

def update_service_charge():
    print("\n--- CẬP NHẬT PHỤ PHÍ DỊCH VỤ TOÀN HỆ THỐNG ---")
    print(f"Phụ phí hiện tại: {MenuItem.service_charge * 100:.0f}%")
    new_rate = float(input("Nhập phụ phí mới (VD: 0.1 = 10%): "))
    if MenuItem.update_service_charge(new_rate):
        print("Cập nhật phụ phí dịch vụ thành công!")

while True:
    print("""
===== HỆ THỐNG QUẢN LÝ THỰC ĐƠN RIKKEI COFFEE =====
1. Xem thực đơn & Giá niêm yết
2. Thêm món mới vào menu
3. Cập nhật trạng thái (Hết hàng/Còn hàng)
4. Điều chỉnh giá gốc của món
5. Cập nhật phụ phí dịch vụ toàn hệ thống
6. Thoát chương trình
======================================================""")
    try:
        choice = int(input("Chọn chức năng (1-6): "))
        if choice == 1:
            display_menu()
        elif choice == 2:
            add_item()
        elif choice == 3:
            update_status()
        elif choice == 4:
            update_price()
        elif choice == 5:
            update_service_charge()
        elif choice == 6:
            print("Cảm ơn bạn đã sử dụng hệ thống Rikkei Coffee!")
            break
        else:
            print("Lựa chọn không hợp lệ!")
    except ValueError:
        print("Lựa chọn không hợp lệ!")