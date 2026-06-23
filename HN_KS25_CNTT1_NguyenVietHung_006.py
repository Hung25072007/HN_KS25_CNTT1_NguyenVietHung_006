class MovieTicket:
    def __init__(self, id, customer_name, movie_name, ticket_price, quantity, discount):
        self.id = id
        self.customer_name = customer_name
        self.movie_name = movie_name
        self.ticket_price = ticket_price
        self.quantity = quantity
        self.discount = discount
        self.total_revenue = self.calculate_revenue()
        self.revenue_type = self.classify_revenue()

    def calculate_revenue(self):
        return (self.ticket_price * self.quantity) - self.discount

    def classify_revenue(self):
        if self.total_revenue >= 1000000:
            return "Rất cao"
        elif self.total_revenue >= 500000:
            return "Cao"
        elif self.total_revenue >= 200000:
            return "Trung bình"
        else:
            return "Thấp"


class MovieTicketManager:
    def __init__(self):
        self.tickets = [
            MovieTicket("1", "hưng", "starwar", 100000, 2, 10000)
        ]

    def show_all(self):
        if len(self.tickets) == 0:
            print("Danh sách vé xem phim đang rỗng")
            return
        for item in self.tickets:
            print(f"Mã vé: {item.id} | Tên khách hàng: {item.customer_name} | Tên phim: {item.movie_name} | "
                  f"Giá một vé: {item.ticket_price} | Số lượng vé: {item.quantity} | Giảm giá: {item.discount} | "
                  f"Tổng doanh thu: {item.total_revenue} | Phân loại doanh thu: {item.revenue_type}")

    def add_ticket(self):
        id_input = input("Nhập vào mã vé: ").strip()
        if not id_input:
            print("Mã vé không được trống!")
            return
        for item in self.tickets:
            if item.id == id_input:
                print("Mã vé đã tồn tại")
                return

        name_input = input("Nhập vào tên khách hàng: ").strip()
        if not name_input:
            print("Tên khách hàng không được trống!")
            return

        movie_input = input("Nhập vào tên phim: ").strip()
        if not movie_input:
            print("Tên phim không được trống!")
            return

        try:
            ticket_input = float(input("Nhập vào giá một vé: "))
            quantity_input = int(input("Nhập vào số lượng vé: "))
            discount_input = float(input("Nhập vào giảm giá của vé: "))
        except ValueError:
            print("Dữ liệu nhập vào không hợp lệ!")
            return

        if ticket_input < 0:
            print("Giá một vé phải lớn hơn hoặc bằng 0")
            return
        if quantity_input < 1 or quantity_input > 100:
            print("Số lượng vé phải là số nguyên từ 1 đến 100")
            return
        if discount_input < 0:
            print("Giảm giá phải lớn hơn hoặc bằng 0")
            return

        new_ticket = MovieTicket(id_input, name_input, movie_input, ticket_input, quantity_input, discount_input)
        self.tickets.append(new_ticket)
        print("Thêm vé xem phim thành công!")

    def update_ticket(self):
        id_input = input("Nhập vào ID vé muốn cập nhật: ").strip()
        for item in self.tickets:
            if item.id == id_input:
                try:
                    new_price = float(input("Nhập vào giá một vé mới: "))
                    new_quantity = int(input("Nhập vào số lượng mới: "))
                    new_discount = float(input("Nhập vào giảm giá mới: "))
                except ValueError:
                    print("Dữ liệu nhập vào không hợp lệ!")
                    return

                if new_price < 0:
                    print("Giá một vé phải lớn hơn hoặc bằng 0")
                    return
                if new_quantity < 1 or new_quantity > 100:
                    print("Số lượng vé phải là số nguyên từ 1 đến 100")
                    return
                if new_discount < 0:
                    print("Giảm giá phải lớn hơn hoặc bằng 0")
                    return

                item.ticket_price = new_price
                item.quantity = new_quantity
                item.discount = new_discount
                item.total_revenue = item.calculate_revenue()
                item.revenue_type = item.classify_revenue()
                print("Cập nhật vé xem phim thành công!")
                return
        print("Không tìm thấy ID vé!")

    def delete_ticket(self):
        id_input = input("Nhập vào ID vé muốn xoá: ").strip()
        for item in self.tickets:
            if item.id == id_input:
                confirm = input("Bạn có chắc muốn xóa vé xem phim này không? (Y/N): ").strip().upper()
                if confirm == "Y":
                    self.tickets.remove(item)
                    print("Xóa vé xem phim thành công!")
                elif confirm == "N":
                    print("Đã hủy thao tác xóa!")
                else:
                    print("Lựa chọn không hợp lệ")
                return
        print("Không tìm thấy vé xem phim cần xóa!")

    def search_ticket(self):
        search_input = input("Nhập vào tên khách hàng hoặc tên phim muốn tìm: ").strip().lower()
        found = False
        for item in self.tickets:
            if search_input in item.customer_name.lower() or search_input in item.movie_name.lower():
                print(f"Mã vé: {item.id} | Khách hàng: {item.customer_name} | Phim: {item.movie_name} | Doanh thu: {item.total_revenue}")
                found = True
        if not found:
            print("Không tìm thấy vé xem phim phù hợp!")


def main():
    manager = MovieTicketManager()
    while True:
        print("""
================ MENU ================
1. Hiển thị danh sách vé xem phim
2. Thêm vé xem phim mới
3. Cập nhật vé xem phim
4. Xóa vé xem phim
5. Tìm kiếm vé xem phim
6. Thoát
=====================================
        """)
        choice = input("Nhập vào lựa chọn của bạn: ").strip()
        if choice == "1":
            manager.show_all()
        elif choice == "2":
            manager.add_ticket()
        elif choice == "3":
            manager.update_ticket()
        elif choice == "4":
            manager.delete_ticket()
        elif choice == "5":
            manager.search_ticket()
        elif choice == "6":
            print("Đã thoát khỏi chương trình")
            break
        else:
            print("Lựa chọn không hợp lệ")

if __name__ == "__main__":
    main()