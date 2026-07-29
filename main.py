import sys
import os
import account

account = account.BankAccount()

def clear_screen():
    os.system("cls")


def show_menu():
    print("========================")
    print("은행 계좌 관리 프로그램")
    print("========================\n")
    print("1. 입금")
    print("2. 출금")
    print("3. 잔액 조회")
    print("4. 거래 내역 조회")
    print("5. 종료")
    print()


def input_menu():
    while True:
        menu = input("메뉴 선택 : ").strip()

        if menu in ("1", "2", "3", "4", "5"):
            return int(menu)

        print("잘못된 메뉴입니다. 1부터 5까지 입력해주세요.")

def input_amount(message):
    while True:
        try:
            amount = int(input(message))

            if amount <= 0:
                print("0보다 큰 금액을 입력해주세요.")
                continue

            return amount

        except ValueError:
            print("정수만 입력해주세요.")


def wait_for_enter():
    input("\n엔터를 누르면 메인 메뉴로 돌아갑니다.")


def main():
    while True:
        clear_screen()
        show_menu()

        menu = input_menu()

        clear_screen()

        if menu == 1:
            amount = input_amount("입금 금액 : ")
            account.deposit(amount)


        elif menu == 2:
            amount = input_amount("출금 금액 : ")
            account.withdraw(amount)

        elif menu == 3:
            account.balance_inquiry()

        elif menu == 4:
            account.transaction_inquiry()

        elif menu == 5:
            sys.exit()

        wait_for_enter()

    if __name__ == "__main__":
        main()


main()