class BankAccount:
    bank_name = "Vietcombank"
    transaction_fee = 2000

    def __init__(self, account_number: str, account_name: str):
        self.account_number = account_number
        self.account_name = account_name 
        self.__balance = 0 

    @property
    def balance(self):
        return self.__balance

    @property
    def account_name(self):
        return self._account_name

    @account_name.setter
    def account_name(self, new_name: str):
        cleaned_name = new_name.strip()
        if not cleaned_name:
            print("Tên tài khoản không được để trống")
            if not hasattr(self, '_account_name'):
                self._account_name = "CHƯA ĐẶT TÊN"
            return
        self._account_name = cleaned_name.upper()

    @staticmethod
    def validate_account_number(account_number: str) -> bool:
        return account_number.isdigit() and len(account_number) == 10

    @classmethod
    def update_transaction_fee(cls, new_fee: int):
        if new_fee < 0:
            print("Phí giao dịch không được âm")
            print(f"Phí giao dịch hiện tại vẫn là {cls.transaction_fee:,} VND")
            return
        cls.transaction_fee = new_fee
        print(f"Đã cập nhật phí giao dịch toàn hệ thống thành {new_fee:,} VND")

    def deposit(self, amount: int):
        if amount <= 0:
            print("Số tiền giao dịch phải lớn hơn 0")
            return
        self.__balance += amount
        print(f"Nạp tiền thành công: +{amount:,} VND")
        print(f"Số dư mới: {self.balance:,} VND")

    def withdraw(self, amount: int):
        if amount <= 0:
            print("Số tiền giao dịch phải lớn hơn 0")
            return
        total_deduction = amount + BankAccount.transaction_fee
        if self.__balance < total_deduction:
            print("Giao dịch thất bại. Số dư không đủ để thanh toán số tiền và phí giao dịch")
            print(f"Số dư mới: {self.balance:,} VND")
            return
        self.__balance -= total_deduction
        print(f"Rút tiền thành công: -{amount:,} VND")
        print(f"Phí giao dịch: {BankAccount.transaction_fee:,} VND")
        print(f"Số dư mới: {self.balance:,} VND")

    def display_info(self):
        print("--- THÔNG TIN TÀI KHOẢN ---")
        print(f"Ngân hàng: {BankAccount.bank_name}")
        print(f"Số tài khoản: {self.account_number}")
        print(f"Tên chủ tài khoản: {self.account_name}")
        print(f"Số dư hiện tại: {self.balance:,} VND")
        print(f"Phí giao dịch: {BankAccount.transaction_fee:,} VND")


def main():
    current_account = None

    while True:
        print("\n===== VIETCOMBANK DIGIBANK SIMULATOR =====")
        print("1. Mở tài khoản mới")
        print("2. Xem thông tin tài khoản")
        print("3. Giao dịch Nạp / Rút tiền")
        print("4. Cập nhật Tên chủ tài khoản")
        print("5. Đổi phí giao dịch hệ thống")
        print("6. Thoát chương trình")
        print("==========================================")
        
        choice = input("Chọn chức năng (1-6): ").strip()

        if choice == "1":
            print("--- MỞ TÀI KHOẢN MỚI ---")
            while True:
                acc_num = input("Nhập số tài khoản 10 chữ số: ").strip()
                if BankAccount.validate_account_number(acc_num):
                    break
                else:
                    print("Số tài khoản không hợp lệ!")
                    print("Số tài khoản phải gồm đúng 10 chữ số.")
            
            acc_name = input("Nhập tên chủ tài khoản: ")
            current_account = BankAccount(account_number=acc_num, account_name=acc_name)
            
            if current_account.account_name == "CHƯA ĐẶT TÊN":
                print("Tài khoản được tạo sơ bộ nhưng tên không hợp lệ. Vui lòng cập nhật lại tên ở Chức năng 4!")
            else:
                print("Mở tài khoản thành công!")
                print(f"Số tài khoản: {current_account.account_number}")
                print(f"Tên chủ tài khoản: {current_account.account_name}")

        elif choice in ["2", "3", "4"]:
            if current_account is None:
                print("Hệ thống chưa có thông tin tài khoản")
                print("Vui lòng mở tài khoản ở Chức năng 1 trước.")
                continue

            if choice == "2":
                current_account.display_info()

            elif choice == "3":
                print("--- GIAO DỊCH NẠP / RÚT TIỀN ---")
                print("1. Nạp tiền")
                print("2. Rút tiền")
                sub_choice = input("Chọn loại giao dịch (1-2): ").strip()
                
                if sub_choice not in ["1", "2"]:
                    print("Lựa chọn giao dịch không hợp lệ.")
                    continue
                
                try:
                    amount = int(input("Nhập số tiền giao dịch: ").strip())
                    if sub_choice == "1":
                        current_account.deposit(amount)
                    elif sub_choice == "2":
                        current_account.withdraw(amount)
                except ValueError:
                    print("Vui lòng nhập số tiền hợp lệ (dạng số nguyên).")

            elif choice == "4":
                print("--- CẬP NHẬT TÊN CHỦ TÀI KHOẢN ---")
                new_name = input("Nhập tên mới: ")
                old_name = current_account.account_name
                current_account.account_name = new_name
                
                if current_account.account_name != old_name and current_account.account_name != "CHƯA ĐẶT TÊN":
                    print(f"Cập nhật thành công. Tên mới: {current_account.account_name}")

        elif choice == "5":
            print("--- ĐỔI PHÍ GIAO DỊCH HỆ THỐNG ---")
            print(f"Phí giao dịch hiện tại: {BankAccount.transaction_fee:,} VND")
            try:
                new_fee = int(input("Nhập phí giao dịch mới: ").strip())
                BankAccount.update_transaction_fee(new_fee)
            except ValueError:
                print("Vui lòng nhập mức phí hợp lệ (dạng số nguyên).")

        elif choice == "6":
            print("Cảm ơn bạn đã sử dụng Vietcombank Digibank!")
            break

        else:
            print("Chức năng không hợp lệ! Vui lòng chọn từ 1 đến 6.")

if __name__ == "__main__":
    main()