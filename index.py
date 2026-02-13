class BankAccount:

    accounts = {}

    def __init__(self, name, balance, secret):
        self.name = name
        self.balance = balance
        self.secret = secret
        BankAccount.accounts[name] = self


    def __check_secret(self, secret):
        return self.secret == secret


    def deposit(self, amount, secret):

        if not self.__check_secret(secret):
            return "Wrong secret!"

        if amount <= 0:
            return "Invalid amount!"

        self.balance += amount
        return f"Deposit success. Balance: {self.balance}"


    def payment(self, service_type, amount, secret):

        if not self.__check_secret(secret):
            return "Wrong secret!"

        if amount <= 0:
            return "Invalid amount!"

        if amount > self.balance:
            return "Not enough balance!"

        self.balance -= amount
        return f"Paid {service_type}: {amount}. Balance: {self.balance}"


    def transfer(self, to_name, amount, secret):

        if not self.__check_secret(secret):
            return "Wrong secret!"

        if to_name not in BankAccount.accounts:
            return "Receiver not found!"

        if amount <= 0:
            return "Invalid amount!"

        if amount > self.balance:
            return "Not enough balance!"

        receiver = BankAccount.accounts[to_name]

        self.balance -= amount
        receiver.balance += amount

        return f"Transfer {amount} to {to_name} success!"
        
# Create accounts

dara = BankAccount("dara", 1000, "123")
visal = BankAccount("visal", 2000, "456")


print("Before Transfer:")
print("dara =", dara.balance)
print("visal =", visal.balance)

# User Input Section

from_name = input("Enter your name: ")
to_name = input("Transfer to: ")

amount = float(input("Enter amount: "))
secret = input("Enter secret: ")

if from_name in BankAccount.accounts:
    user = BankAccount.accounts[from_name]
    print(user.transfer(to_name, amount, secret))
else:
    print("Account not found!")


print("After Transfer:")
print("dara =", dara.balance)
print("visal =", visal.balance)
