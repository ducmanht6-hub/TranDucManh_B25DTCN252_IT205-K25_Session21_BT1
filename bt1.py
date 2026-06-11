import logging

logging.basicConfig(
    filename="momo_transactions.log",
    level=logging.INFO,
    format="[%(asctime)s] - [%(levelname)s] - %(message)s"
)

balance = 0

def phone_num_check(phone_number):
    if len(phone_number) != 10 or not phone_number.isdigit() or not phone_number.startswith('0'):
        return False
    return phone_number

def add_money():
    print('\n--- NẠP TIỀN VÀO VÍ ---')
    try:
        input_money = int(input('Nhập số tiền cần nạp:'))
        if not input_money:
            print('Số tiền không được để trống!')
            return
        
        if input_money <= 0:
            print('Số tiền giao dịch phải lớn hơn 0.')
            logging.error(f'InvalidAmountError: Attempted to process {input_money} VND.')
            return
        
        global balance
        balance += input_money
        print(f'Nạp tiền thành công: +{input_money} VND')
        print(f'Số dư hiện tại: {balance} VND')
        logging.info(f'Deposit successful: +{input_money} VND. Current Balance: {balance}')
        
    except ValueError:
        print('Vui lòng nhập số tiền hợp lệ.')
        logging.error('ValueError: Invalid numeric input for deposit.')

def transfer_money():
    global balance
    print('\n--- CHUYỂN TIỀN ---')
    while True:
        try:
            input_phonenum = (input('Nhập số điện thoại người nhận: '))
            if phone_num_check(input_phonenum) == False:
                print('Số điện thoại không đúng định dạng!')
                return
            
            input_money = int(input('Nhập số tiền cần chuyển:'))
            if not input_money:
                print('Số tiền không được để trống!')
                return
            
            if input_money <= 0:
                print('Số tiền giao dịch phải lớn hơn 0.')
                logging.error(f'InvalidAmountError: Attempted to process {input_money} VND.')
                return
            
            elif input_money > balance:
                print('Giao dịch thất bại: Số dư của bạn không đủ.')
                print(f'Số dư hiện tại: {balance} VND')
                logging.error(f'InsufficientBalanceError: Attempted to transfer {input_money} VND with balance {balance} VND.')
                return
            
            elif input_money >= 10000000:
                balance -= input_money
                print(f'Chuyển tiền thành công tới số điện thoại {input_phonenum}.')
                print(f'Số tiền đã chuyển: {input_money} VND')
                print(f'Số dư còn lại: {balance} VND')
                logging.warning(f'High value transaction detected: {input_money} VND to {input_phonenum}')
                return
            
            else:
                balance -= input_money
                print(f'Chuyển tiền thành công tới số điện thoại {input_phonenum}.')
                print(f'Số tiền đã chuyển: {input_money} VND')
                print(f'Số dư còn lại: {balance} VND')
                logging.info(f'Transfer successful: -{input_money} VND to {input_phonenum}. Current Balance: {balance}')
                return
            
        except ValueError:
            print('Vui lòng nhập số tiền hợp lệ.')
            logging.error('ValueError: Invalid numeric input for deposit.')  

def transactions_history():
    print('\n--- 5 SỰ KIỆN GẦN NHẤT TRONG HỆ THỐNG ---')

    try:
        with open("momo_transactions.log", "r", encoding="utf-8") as file:
            logs = file.readlines()

        if not logs:
            print("Chưa có lịch sử giao dịch.")
            return

        recent_logs = logs[-5:] 

        for log in recent_logs:
            print(log.strip())

    except FileNotFoundError:
        print("Chưa có file log nào được tạo.")
    
def current_balance():
    global balance
    print('--- SỐ DƯ VÍ MOMO ---')
    print(f'Số dư hiện tại: {balance} VND')
    logging.info(f'Balance checked. Current Balance: {balance}')

def main():
    while True:
        print('\n========== VÍ MOMO GIẢ LẬP ==========')
        print('1. Nạp tiền vào ví')
        print('2. Chuyển tiền')
        print('3. Xem lịch sử hệ thống')
        print('4. Xem số dư tài khoản')
        print('5. Thoát chương trình ')
        print('=' * 37)
        choice = input('Chọn chức năng (1-5):')
        match choice:
            case '1':
                add_money()
            case '2':
                transfer_money()
            case '3':
                transactions_history()
            case '4':
                current_balance()
            case '5':
                print('Cảm ơn bạn đã sử dụng!')
                break
            case _:
                print('Vui lòng nhập lại lựa chọn!')
                
main()