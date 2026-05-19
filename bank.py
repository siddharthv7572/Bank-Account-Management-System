class BankAccount:

    def __init__(self, name, acc_no, balance):
        self.name = name
        self.acc_no = acc_no
        self.balance = balance


    def deposit(self, amount):
        self.balance = self.balance + amount
        print("Deposited:", amount)


    def withdraw(self, amount):

        if amount > self.balance:
            print("Insufficient Balance")

        else:
            self.balance = self.balance - amount
            print("Withdrawn:", amount)


    def display_balance(self):
        print("Balance:", self.balance)


    def account_details(self):
        print("Name:", self.name)
        print("Account Number:", self.acc_no)
        print("Balance:", self.balance)



acc1 = BankAccount("Siddharth", 12345, 1000)

acc1.deposit(500)

acc1.withdraw(200)

acc1.display_balance()

acc1.account_details()