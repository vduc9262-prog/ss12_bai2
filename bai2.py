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
    choice = int(input("""===== HỆ THỐNG QUẢN LÝ TÀI KHOẢN TIẾT KIỆM TECHBANK =====
1. Xem danh sách sổ tiết kiệm
2. Mở sổ tiết kiệm mới
3. Cập nhật thông tin sổ tiết kiệm
4. Tất toán hoặc xóa sổ tiết kiệm
5. Tính lãi dự kiến khi đến hạn
6. Kiểm tra điều kiện rút trước hạn
7. Thoát chương trình 
 Hãy nhập lựa chọn : """))
    match choice: 
        case 1:
            print('Danh sách sổ tiết kiệm:')
            print()
            for i,acc in enumerate(saving_accounts,1):
                print(f'{i}. Mã số: {acc['account_id']} | khách hàng: {acc['customer_name']} | Số tiền gửi: {acc['balance']} | Kì Hạn: {acc['term_months']} tháng | Lãi suất: {acc['interest_rate']} năm | Trạng thái: {acc['status']}')
            print()
            if saving_accounts == []:
                print('Danh sách sổ tiết kiệm hiện đang trống')
                print()

             
        case 2:
            saving_id = input("Nhập mã sổ tiết kiệm: ").strip().upper()

            check = False 

            for i in saving_accounts:
                if saving_id == i['account_id']:
                    check = True
                    break
            if  check:
                print('mã id bị trùng')
                continue

            customer_name = input("Nhập tên khách hàng: ")

            if customer_name == "":
                    print('ko dc để trống vui lòng nhập lại')
                    continue

            deposit_amount = int(input("Nhập số tiền gửi: "))

            if deposit_amount <= 0:
                print("Số tiền gửi phải lớn hơn 0!")
                continue
           
            term_months = int(input("Nhập kỳ hạn gửi theo tháng: "))

            if term_months <= 0:
                print(" kí hạn gửi phải lớn hơn 0!")
                continue
           
            annual_interest_rate = float(input("Nhập lãi suất năm: "))

            if annual_interest_rate <= 0:
                print("Lãi suất năm phải lớn hơn 0!")
                continue


            new_saving = {
            "saving_id": saving_id,
            "customer_name": customer_name,
            "deposit_amount": deposit_amount,
            "term_months": term_months,
            "annual_interest_rate": annual_interest_rate,
            "status": "active"
            }
            saving_accounts.append(new_saving)

            print('đã thêm thành công !')
                
        case 3:
            saving_id = input("Nhập mã sổ tiết kiệm cần cập nhật: ").strip().upper()

            found = False

            for book in saving_accounts:

                if book["saving_id"] == saving_id:

                    found = True

                    if book["status"] == "closed":
                        print("Không thể cập nhật sổ tiết kiệm đã tất toán!")
                        break

                    customer_name = input("Nhập tên khách hàng mới: ").strip()

                    if customer_name == "":
                        print("Tên khách hàng không được để trống!")
                        break

                    deposit_amount = input("Nhập số tiền gửi mới: ").strip()

                    if not deposit_amount.isdigit():
                        print("Số tiền gửi phải là số nguyên dương!")
                        break

                    deposit_amount = int(deposit_amount)

                    if deposit_amount <= 0:
                        print("Số tiền gửi phải lớn hơn 0!")
                        break

                    term_months = input("Nhập kỳ hạn mới theo tháng: ").strip()

                    if not term_months.isdigit():
                        print("Kỳ hạn phải là số nguyên dương!")
                        break

                    term_months = int(term_months)

                    if term_months <= 0:
                        print("Kỳ hạn phải lớn hơn 0!")
                        break

                    annual_interest_rate = input("Nhập lãi suất năm mới: ").strip()

                    if not annual_interest_rate.replace(".", "").isdigit():
                        print("Lãi suất không hợp lệ!")
                        break

                    annual_interest_rate = float(annual_interest_rate)

                    if annual_interest_rate <= 0:
                        print("Lãi suất phải lớn hơn 0!")
                        break

                    book["customer_name"] = customer_name
                    book["deposit_amount"] = deposit_amount
                    book["term_months"] = term_months
                    book["annual_interest_rate"] = annual_interest_rate

                    print("Cập nhật sổ tiết kiệm thành công!")
                    break

                if not found:
                    print("Không tìm thấy mã sổ tiết kiệm!")

        case 4:

            saving_id = input("Nhập mã sổ tiết kiệm cần tất toán/xóa: ").strip().upper()

            found = False

            for book in saving_accounts:

                if book["saving_id"] == saving_id:

                    found = True

                    if book["status"] == "closed":
                        print("Sổ tiết kiệm này đã tất toán!")
                        break

                    book["status"] = "closed"

                    print("Tất toán sổ tiết kiệm thành công!")
                    break

            if not found:
                print("Không tìm thấy mã sổ tiết kiệm!")
        case 5:
            # Nhập mã sổ tiết kiệm và chuẩn hóa
                input_id = input('Nhập mã sổ tiết kiệm cần tính lãi').strip().upper()
                check = False

                # Tìm sổ cần tính lãi
                for account in saving_accounts:
                    if account['account_id'] == input_id:
                        check = True

                        # Kiểm tra trạng thái sổ
                        if account['status'] == 'active':
                            # Tính lãi và hiển thị tổng tiền
                            interest = account['balance'] * account['interest_rate'] / 100 * account['term_months'] / 12
                            total = account['balance'] + interest

                            print(f'Tiền lãi: {interest}, tiền thực nhận: {total}')
                        else:
                            # In thông báo nếu sổ inactive
                            print('Trạng thái sổ không active')

                        break

                if not check:
                    # In thông báo nếu không tìm thấy
                    print('Không tìm thấy sổ tiết kiệm')
        case 6:


            input_id = input('Nhập mã sổ tiết kiệm cần kiểm tra: ').strip().upper()
            check = False

                # Tìm sổ cần rút trước hạn
            for account in saving_accounts:
                if account['account_id'] == input_id:
                    check = True

                    # Kiểm tra trạng thái sổ
                    if(account['status'] == 'active'):

                        # Nhập số tháng
                        month = int(input('Nhập số tháng thực gửi: '))

                        # Kiểm tra số tháng nguyên dương, nhỏ hơn thực gửi
                        if(month > 0 and month < account['term_months']):

                            # Tính số tiền lãi và tổng tiền
                            # Số tiền gửi * Lãi suất năm / 100 * Kỳ hạn gửi / 12
                            interest = account['balance'] * 0.5 / 100 * month / 12
                            total = account['balance'] + interest

                    else:
                        # In thông báo nếu sổ inactive
                        print('Trạng thái sổ không active')

                    break
            if not check:
                    # In thông báo nếu không tìm thấy
                print('Không tìm thấy sổ tiết kiệm')

        case 7:
            print('thoát chương trình ! ')
            break
        case _:
            print("lỗi cú pháp !")