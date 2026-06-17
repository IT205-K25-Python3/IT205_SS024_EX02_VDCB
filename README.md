Hậu quả khi để thuộc tính points public: Việc này vi phạm nguyên tắc Đóng gói (Encapsulation). Khi dữ liệu bị thay đổi tùy tiện (nhập số âm, nhập kiểu chuỗi), các phép toán logic phía sau (như cộng điểm tích lũy, quy đổi voucher) sẽ gặp lỗi logic hoặc gây crash hệ thống (Runtime Error). Điều này làm hỏng tính toàn vẹn của dữ liệu (Data Integrity) trong CSDL, gây khó khăn cho việc kiểm toán và báo cáo tài chính.

Decorator để "lọc" dữ liệu: Để tạo một bộ lọc (getter/setter) trong Python, chúng ta cần sử dụng @property (để truy cập/đọc) và @points.setter (để kiểm duyệt/ghi).

Vấn đề của tham số self: Tham số self đại diện cho một instance (thể hiện) cụ thể của class. Hàm is_eligible_for_voucher không truy cập vào bất kỳ thuộc tính nào của đối tượng (như self.points hay self.customer_name), nên việc truyền self là dư thừa, ép buộc người dùng phải tạo ra một đối tượng "rác" không cần thiết chỉ để gọi hàm.

Static Method: Để gọi hàm trực tiếp từ class mà không cần tạo object, ta dùng decorator @staticmethod.

Sự khác biệt: @staticmethod không nhận bất kỳ tham số ẩn nào (không nhận self và cũng không nhận cls). Ngược lại, @classmethod nhận đối số cls làm tham số đầu tiên, cho phép hàm truy cập vào các thuộc tính hoặc phương thức của chính lớp đó (thường dùng để tạo các factory method).
