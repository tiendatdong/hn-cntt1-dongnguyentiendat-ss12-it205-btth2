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
    print("===== HỆ THỐNG QUẢN LÝ TÀI KHOẢN TIẾT KIỆM TECHBANK =====")
    print("1. Xem danh sách sổ tiết kiệm")
    print("2. Mở sổ tiết kiệm mới")
    print("3. Cập nhật thông tin sổ tiết kiệm")
    print("4. Tất toán hoặc xóa sổ tiết kiệm")
    print("5. Tính lãi dự kiến khi đến hạn")
    print("6. Kiểm tra điều kiện rút trước hạn")
    print("7. Thoát chương trình")
    try:
        choose = int(input("Nhập lựa chọn của bạn (1-5): "))
    except ValueError:
        print("Lựa chọn không hợp lệ")
        continue
    if choose == 1:
        if not saving_accounts:
            print("Danh sách sổ tiết kiệm hiện đang trống")
        else:
            print("Danh sách sổ sách tiết kiệm")
            for i, accounts in enumerate(saving_accounts, start = 1):
                print(i, accounts)
    elif choose == 2:
        while True:
            new_id = input("Nhập mã số tiết kiệm mới: ").strip().upper()
            if new_id == "":
                print("Mã sổ tiết kiệm không được để trống")
            elif any(acc["account_id"] == new_id for acc in saving_accounts):
                print("Mã số tiết kiệm này đã tồn tại")
            elif new_id.isdigit():
                print("Mã sổ không phải số")
            else:
                break
        while True:
            new_name = input("Nhập tên khách hàng mới: ").strip().title()
            if new_name == "":
                print("Tên khách hàng không được để trống")
            else :
                break
        while True:
            new_balance = int(input("Nhập số tiền gửi: "))
            if new_balance < 0:
                print("Số tiền gửi phải là số nguyên dương")
            else:
                break
        while True:
            new_term = int(input("Nhập kỳ hạn gửi theo tháng: "))
            if new_term < 0:
                print("Kỳ hạn gửi phải là số nguyên dương.")
            else:
                break
        while True:
            new_rate = float(input("Nhập lãi suất năm: "))
            if new_term < 0:
                print("Lãi suất năm phải là số thực lớn hơn 0")
            else:
                break
        new_accounts = {
            "account_id" : new_id,
            "customer_name" : new_name,
            "balance" : new_balance,
            "term_months" : new_term,
            "interest_rate" : new_rate,
            "status": "active"
        }
        saving_accounts.append(new_accounts)
        print("Danh sách sổ tiết kiệm sau khi thêm là")
        for i, new_prd in enumerate(saving_accounts, start = 1):
            print(i, new_prd)
    elif choose == 3:
        while True:
            new_code = input("Nhập mã số tiết kiệm muốn cập nhật: ").strip().upper()
            if not any(acc["account_id"] == new_code for acc in saving_accounts):
                print("Mã số tiết kiệm này không tồn tại")
            elif new_code == "":
                print("Mã sổ tiết kiệm không được để trống")
            elif new_code.isdigit():
                print("Mã sổ không phải số")
            else:
                break
        while True:
            new_names = input("Nhập tên khách hàng mới: ").strip().title()
            if new_names == "":
                print("Tên khách hàng không được để trống")
            else :
                break
        while True:
            new_balances = int(input("Nhập số tiền gửi: "))
            if new_balances < 0:
                print("Số tiền gửi phải là số nguyên dương")
            else:
                break
        while True:
            new_terms = int(input("Nhập kỳ hạn gửi theo tháng: "))
            if new_terms < 0:
                print("Kỳ hạn gửi phải là số nguyên dương.")
            else:
                break
        while True:
            new_rates = float(input("Nhập lãi suất năm: "))
            if new_rates < 0:
                print("Lãi suất năm phải là số thực lớn hơn 0")
            else:
                break
        new_status = input("Nhập trạng thái sổ: ").strip().lower()
        if new_status == "active":
            print("Được phép cập nhật")
            accounts["account_id"] = new_code
            accounts["customer_name"] = new_names
            accounts["balance"] = new_balances
            accounts["term_months"] = new_terms
            accounts["interest"] = new_rates
            print("Danh sách sau khi đã cập nhật là")
            for i, new_prds in enumerate(saving_accounts, start = 1):
                print(i, new_prds)
        elif new_status == "closed":
            print("Không thể cập nhật sổ tiết kiệm đã tất toán!")
            break
    elif choose == 4:
        delete_acc = input("Nhập mã sổ tiết kiệm cần tất toán/xóa: ").strip().upper()
        found = False
        for acc in saving_accounts:
            if acc["account_id"] == delete_acc:
                found = True
                acc["status"] = "closed"
                print("Sổ tiết kiệm đã tất toán")
                break
        if not found:
            print("Mã sổ tiết kiệm không tồn tại")

    elif choose == 5:
        code = input("Nhập mã sổ tiết kiệm cần tính lãi: ").strip().upper()
        found = False
        for acc in saving_accounts:
            if acc["account_id"] == code:
                found = True
                principal = acc["balance"]
                rate = acc["interest_rate"] / 100
                months = acc["term_months"]
                interest = principal * rate * (months / 12)
                print(f"Lãi dự kiến khi đến hạn: {interest:,.0f} VND")
                break
        if not found:
            print("Mã số tiết kiệm không tồn tại")
    elif choose == 6:
        code = input("Nhập mã sổ tiết kiệm cần kiểm tra: ").strip().upper()
        found = False
        for acc in saving_accounts:
            if acc["account_id"] == code:
                found = True
                if acc["term_months"] < 6:
                    print("Không được phép rút trước hạn với kỳ hạn dưới 6 tháng")
                else:
                    print("Có thể rút trước hạn nhưng lãi suất sẽ thấp hơn")
                break
        if not found:
            print("Mã số tiết kiệm không tồn tại")
    elif choose == 7:
        print("Thoát chương trình......")
        break
