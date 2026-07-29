import datetime
import storage


class BankAccount:
    def __init__(self):
        self.balance, self.transactions = storage.load_data()

    def deposit(self, amount):
        self.balance += amount

        self.transactions.append({
            "type": "입금",
            "amount": amount,
            "timestamp": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        })

        print(f"{amount:,}원이 입금되었습니다.")
        storage.save_data(self.balance, self.transactions)

    def withdraw(self, amount):
        if self.balance >= amount:
            self.balance -= amount

            self.transactions.append({
                "type": "출금",
                "amount": amount,
                "timestamp": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            })

            print(f"{amount:,}원이 출금되었습니다.")
            storage.save_data(self.balance, self.transactions)
        else:
            print("잔액이 부족합니다.")

    def balance_inquiry(self):
        balance, _ = storage.load_data()

        print("현재 잔액")
        print(f"{balance:,}원")

    def transaction_inquiry(self):
        _, transactions = storage.load_data()

        if not transactions:
            print("거래 내역이 없습니다.")
            return

        for transaction in transactions:
            print(f"[{transaction['timestamp']}]")
            print(transaction["type"])
            print(f"{transaction['amount']:,}원")
            print("----------------------------")