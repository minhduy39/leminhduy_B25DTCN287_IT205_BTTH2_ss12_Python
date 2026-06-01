# 1. Phân tích Input/Output
# Input: Các chuỗi ký tự nhập từ bàn phím thông qua input(). Do chưa dùng try-except,
# tất cả các giá trị số (số tiền, kỳ hạn, lãi suất) bắt buộc phải được kiểm tra tính 
# hợp lệ ở dạng chuỗi (str) trước khi chuyển đổi sang số (int, float).

# Output: Các thông báo lỗi tương ứng với 8 Bẫy dữ liệu (Edge Cases) hoặc kết quả in danh sách,
# số tiền lãi theo đúng định dạng yêu cầu.

# 2. Giải pháp kiểm tra dữ liệu 
# Kiểm tra số nguyên dương (Số tiền, Kỳ hạn, Số tháng thực gửi):
# Sử dụng .isdigit() (Chuỗi chỉ chứa các ký tự số từ 0-9). Sau khi xác định là số,
# ta ép kiểu sang int và kiểm tra tiếp điều kiện phải > 0.

# Kiểm tra số thực dương (Lãi suất năm):
# Một số thực hợp lệ (ví dụ: 6.5) khi bỏ dấu chấm . đi thì phần còn lại phải là số nguyên (isdigit()). 
# Ta dùng mẹo: chuoi_nhap.replace('.', '', 1).isdigit(). Sau đó ép kiểu sang float và kiểm tra > 0.

# Danh sách dữ liệu mẫu ban đầu
saving_accounts = [
    {
        "account_id": "STK001",
        "customer_name": "Nguyễn Văn An",
        "balance": 50000000,
        "term_months": 6,
        "interest_rate": 6.5,
        "status": "active"
    },
    {
        "account_id": "STK002",
        "customer_name": "Trần Thị Bình",
        "balance": 120000000,
        "term_months": 12,
        "interest_rate": 7.2,
        "status": "active"
    }
]

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ TÀI KHOẢN TIẾT KIỆM TECHBANK =====")
    print("1. Xem danh sách sổ tiết kiệm")
    print("2. Mở sổ tiết kiệm mới")
    print("3. Cập nhật thông tin sổ tiết kiệm")
    print("4. Tất toán hoặc xóa sổ tiết kiệm")
    print("5. Tính lãi dự kiến khi đến hạn")
    print("6. Kiểm tra điều kiện rút trước hạn")
    print("7. Thoát chương trình")
    
    choice = input("Nhập lựa chọn của bạn (1-7): ").strip()
    
    match choice:
        case "1":
            if len(saving_accounts) == 0:
                print("Danh sách sổ tiết kiệm hiện đang trống")
            else:
                print("Danh sách sổ tiết kiệm:")
                stt = 1
                for acc in saving_accounts:
                    print(f"{stt}. Mã sổ: {acc['account_id']} | Khách hàng: {acc['customer_name']} | "
                          f"Số tiền gửi: {acc['balance']} | Kỳ hạn: {acc['term_months']} tháng | "
                          f"Lãi suất: {acc['interest_rate']}%/năm | Trạng thái: {acc['status']}")
                    stt += 1

        case "2":
            acc_id_input = input("Nhập mã sổ tiết kiệm: ").strip().upper()
            
            is_duplicate = False
            for acc in saving_accounts:
                if acc["account_id"] == acc_id_input:
                    is_duplicate = True
                    break
            if is_duplicate:
                print("Mã sổ tiết kiệm đã tồn tại!")
                continue
                
            cust_name_input = input("Nhập tên khách hàng: ").strip()
            if cust_name_input == "":
                print("Tên khách hàng không được để trống")
                continue
                
            balance_str = input("Nhập số tiền gửi: ").strip()
            term_str = input("Nhập kỳ hạn gửi theo tháng: ").strip()
            if not balance_str.isdigit() or not term_str.isdigit():
                print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
                continue
                
            balance_int = int(balance_str)
            term_int = int(term_str)
            if balance_int <= 0 or term_int <= 0:
                print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
                continue

            rate_str = input("Nhập lãi suất năm: ").strip()
            if not rate_str.replace('.', '', 1).isdigit():
                print("Lãi suất không hợp lệ!")
                continue
                
            rate_float = float(rate_str)
            if rate_float <= 0:
                print("Lãi suất không hợp lệ!")
                continue
                
            new_acc = {
                "account_id": acc_id_input,
                "customer_name": cust_name_input,
                "balance": balance_int,
                "term_months": term_int,
                "interest_rate": rate_float,
                "status": "active"
            }
            saving_accounts.append(new_acc)
            print(f"Mở sổ tiết kiệm {acc_id_input} thành công!")

        case "3":
            acc_id_input = input("Nhập mã sổ tiết kiệm cần cập nhật: ").strip().upper()
            
            found_account = None
            for acc in saving_accounts:
                if acc["account_id"] == acc_id_input:
                    found_account = acc
                    break
            
            if found_account is None:
                print("Không tìm thấy mã sổ tiết kiệm!")
                continue
                
            if found_account["status"] == "closed":
                print("Không thể cập nhật sổ tiết kiệm đã tất toán!")
                continue
                
            cust_name_input = input("Nhập tên khách hàng mới: ").strip()
            if cust_name_input == "":
                print("Tên khách hàng không được để trống")
                continue
                
            balance_str = input("Nhập số tiền gửi mới: ").strip()
            term_str = input("Nhập kỳ hạn mới theo tháng: ").strip()
            if not balance_str.isdigit() or not term_str.isdigit():
                print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
                continue
                
            balance_int = int(balance_str)
            term_int = int(term_str)
            if balance_int <= 0 or term_int <= 0:
                print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
                continue

            rate_str = input("Nhập lãi suất năm mới: ").strip()
            if not rate_str.replace('.', '', 1).isdigit():
                print("Lãi suất không hợp lệ!")
                continue
                
            rate_float = float(rate_str)
            if rate_float <= 0:
                print("Lãi suất không hợp lệ!")
                continue
                
            found_account["customer_name"] = cust_name_input
            found_account["balance"] = balance_int
            found_account["term_months"] = term_int
            found_account["interest_rate"] = rate_float
            print(f"Cập nhật thông tin sổ {acc_id_input} thành công!")

        case "4":
            acc_id_input = input("Nhập mã sổ tiết kiệm cần tất toán/xóa: ").strip().upper()
            
            found_account = None
            for acc in saving_accounts:
                if acc["account_id"] == acc_id_input:
                    found_account = acc
                    break
                    
            if found_account is None:
                print("Không tìm thấy mã sổ tiết kiệm")
                continue
                
            found_account["status"] = "closed"
            print(f"Tất toán sổ tiết kiệm {acc_id_input} thành công! Trạng thái chuyển thành 'closed'.")

        case "5":
            acc_id_input = input("Nhập mã sổ tiết kiệm cần tính lãi: ").strip().upper()
            
            found_account = None
            for acc in saving_accounts:
                if acc["account_id"] == acc_id_input:
                    found_account = acc
                    break
                    
            if found_account is None:
                print("Không tìm thấy mã sổ tiết kiệm")
                continue
                
            if found_account["status"] == "closed":
                print("Không thể thao tác với sổ tiết kiệm đã tất toán")
                continue
                
            interest = found_account["balance"] * (found_account["interest_rate"] / 100) * (found_account["term_months"] / 12)
            total_received = found_account["balance"] + interest
            print(f"--- Kết quả tính lãi dự kiến cho sổ {acc_id_input} ---")
            print(f"Tiền lãi dự kiến: {interest:,.2f} VND")
            print(f"Tổng tiền nhận khi đến hạn: {total_received:,.2f} VND")

        case "6":
            acc_id_input = input("Nhập mã sổ tiết kiệm cần kiểm tra: ").strip().upper()
            
            found_account = None
            for acc in saving_accounts:
                if acc["account_id"] == acc_id_input:
                    found_account = acc
                    break
                    
            if found_account is None:
                print("Không tìm thấy mã sổ tiết kiệm")
                continue
                
            if found_account["status"] == "closed":
                print("Không thể thao tác với sổ tiết kiệm đã tất toán")
                continue
                
            actual_months_str = input("Nhập số tháng thực gửi: ").strip()
            if not actual_months_str.isdigit():
                print("Số tháng thực gửi không hợp lệ!")
                continue
                
            actual_months_int = int(actual_months_str)
            if actual_months_int <= 0:
                print("Số tháng thực gửi không hợp lệ!")
                continue
                
            if actual_months_int < found_account["term_months"]:
                print(">> Thông báo: Khách hàng rút trước hạn. Áp dụng lãi suất không kỳ hạn: 0.5%/năm.")
                applied_rate = 0.5
            else:
                print(">> Thông báo: Khách hàng rút đúng hoặc sau hạn. Áp dụng lãi suất ban đầu.")
                applied_rate = found_account["interest_rate"]
                
            actual_interest = found_account["balance"] * (applied_rate / 100) * (actual_months_int / 12)
            actual_total = found_account["balance"] + actual_interest
            
            print(f"--- Kết quả tất toán thực tế cho sổ {acc_id_input} ---")
            print(f"Lãi suất áp dụng: {applied_rate}%/năm")
            print(f"Tiền lãi thực nhận: {actual_interest:,.2f} VND")
            print(f"Tổng tiền thực nhận: {actual_total:,.2f} VND")

        case "7":
            print("Cảm ơn bạn đã sử dụng Hệ thống TechBank Savings Management. Tạm biệt!")
            break

        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại")