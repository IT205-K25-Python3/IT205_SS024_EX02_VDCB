class MemberCard:
    def __init__(self, customer_name, points=0):
        self.customer_name = customer_name
        self.__points = points  # Đóng gói với Name Mangling

    @property
    def points(self):
        return self.__points

    @points.setter
    def points(self, value):
        # Kiểm duyệt dữ liệu trước khi gán
        if isinstance(value, int) and value >= 0:
            self.__points = value
        else:
            print("Lỗi: Dữ liệu điểm không hợp lệ!")

    def add_points(self, amount):
        if amount > 0:
            self.points += amount  # Sử dụng setter đã được kiểm duyệt

    @staticmethod
    def is_eligible_for_voucher(bill_amount):
        # Hàm tiện ích độc lập
        return bill_amount >= 200000

# --- KỊCH BẢN TEST SAU KHI REFACTORING ---

card1 = MemberCard("Le Van C", 100)

# 1. Thử gán giá trị sai
print("--- Thử nghiệm gán giá trị sai ---")
card1.points = -50  # Hệ thống sẽ in thông báo lỗi và giữ nguyên giá trị cũ

# 2. Gọi hàm check voucher trực tiếp từ Class
print("\n--- Thử nghiệm Static Method ---")
result = MemberCard.is_eligible_for_voucher(250000)
print(f"Hóa đơn 250k có được tặng Voucher không? {result}")

# 3. Kiểm tra lại trạng thái khách hàng
print(f"\nKhách hàng: {card1.customer_name} | Điểm hiện tại: {card1.points}")