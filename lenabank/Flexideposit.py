from FixedDeposit import FixedDeposit
from typing import override
from Account import Account
class FlexiDeposit(FixedDeposit):
    @override
    def withdraw(self, withdraw_description: str, amount: float)-> None:
        if amount > self.balance:
            raise Exception("cannot withdraw more than balance")
        if amount % 1000 != 0:
            raise Exception("Please enter amount in multiple of thousands")
        return Account.withdraw(self,withdraw_description, amount)