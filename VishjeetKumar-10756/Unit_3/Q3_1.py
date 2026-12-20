# Name: vishjeet kumar
# Roll Number: RU-25-10756
# Unit: 3 | Question: 3.1
from math import isfinite

class BankAccount:
    total_accounts = 0
    interest_rate = 4

    def __init__(self, number):
        self._number = number
        self.__balance = 0
        self.history = []
        BankAccount.total_accounts += 1

    @staticmethod
    def validate(number):
        return number.isdigit() and len(number) == 6

    @classmethod
    def update_rate(cls, rate):
        cls.interest_rate = rate

    def deposit(self, amount):
        if isfinite(amount) and amount > 0 and isfinite(self.__balance + amount):
            self.__balance += amount
            self.history.append(f'Deposit: {amount:g}')
            return True
        return False

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            self.history.append(f'Withdrawal: {amount:g}')
            return True
        return False

    def transfer(self, other, amount):
        if other is not self and isfinite(other.__balance + amount) and self.withdraw(amount):
            other.deposit(amount)
            self.history.append(f'Transfer to {other._number}: {amount:g}')
            other.history.append(f'Transfer from {self._number}: {amount:g}')
            return True
        return False

    def display(self):
        print(f'Balance: {self.__balance:.2f}')
        print('History:', self.history)


def main():
    accounts = {}
    while True:
        print('\n1.Create 2.Deposit 3.Withdraw 4.Transfer 5.Display 6.Interest 0.Exit')
        ch = input('Choice: ')
        try:
            if ch == '0':
                break
            if ch == '6':
                rate = float(input('New interest rate: '))
                if not isfinite(rate) or rate < 0:
                    raise ValueError
                BankAccount.update_rate(rate)
                print('Interest rate:', BankAccount.interest_rate)
                continue
            if ch not in ('1', '2', '3', '4', '5'):
                print('Invalid choice')
                continue
            num = input('Account number: ')
            if ch == '1':
                if BankAccount.validate(num) and num not in accounts:
                    accounts[num] = BankAccount(num)
                    print('Account created. Total:', BankAccount.total_accounts)
                else:
                    print('Invalid or duplicate account number')
                continue
            a = accounts[num]
            if ch == '5':
                a.display()
                continue
            if ch == '4':
                other = accounts[input('Receiver account: ')]
            amount = float(input('Amount: '))
            if ch == '2':
                ok = a.deposit(amount)
            elif ch == '3':
                ok = a.withdraw(amount)
            else:
                ok = a.transfer(other, amount)
            print('Success' if ok else 'Transaction rejected')
        except KeyError:
            print('Account not found')
        except ValueError:
            print('Invalid number')

if __name__ == '__main__':
    main()
