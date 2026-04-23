from Account import Account
from typing import override
class FixedDeposit(Account):
    @override
    def withdraw(self, withdraw_description: str, amount: float)-> None:
        raise Exception("Cannot withdraw from FD")


sa = FixedDeposit(1001,"amit", 1000)
sa.withdraw("party", 1000)