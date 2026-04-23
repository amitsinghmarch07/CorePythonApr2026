from abc import ABC, abstractmethod
class Account:
    def __init__(self,account_number: int, holder_name: str, balance: float= 0.0):
        self._account_number: int = account_number
        self.holder_name: str = holder_name
        self.__balance: float = balance
        self.transactions : list[tuple[str, float, str]] = []

    def print(self):
        print(f"account number: - {self._account_number}")
        print(f"holder name: - {self.holder_name}")
        print(f"balance is : - {self.__balance:.2f}")
        print("*"*80)

        for txn in self.transactions:
            description, amount, type = txn
            print(f"{description:20} {amount:20.2f} {type.upper()}")
    
    @property
    def balance(self):
        return self.__balance
    
    @balance.setter
    def balance(self, value):
        if value < 0:
            return
        self.__balance = value

    def __str__(self):
        return f"Account number : - {self._account_number} balance : - {self.__balance}"

    def __repr__(self):
        return f"Account(account_number = {self._account_number}, holder_name = '{self.holder_name}', balance = {self.balance})"

    def __gt__(self, rhs):
        return self.balance > rhs.balance
    
    def __del__(self):
        print(f"holder name : -₹ {self.holder_name} deleted")


    def deposit(self, deposit_description: str, amount: float):
        self.balance += amount
        self.transactions.append((deposit_description, amount, "cr"))
    
    @abstractmethod
    def withdraw(self, withdraw_description: str, amount: float)-> None:
        self.balance -= amount
        self.transactions.append((withdraw_description, amount, "dr"))
    
guido = Account(account_number = 2354531515, holder_name="guido",balance = 100000000000)
guido.deposit("salary", 100000000)
guido.withdraw("food", 10000)
guido.print()

