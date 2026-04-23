from Account import Account
from typing import override
class SavingsAccount(Account):
    @override
    def withdraw(self, withdraw_description: str, amount: float):
        if self.balance - amount < 3000:
            print("greebi me aata gila mat kr")
        else:
            super().withdraw(withdraw_description, amount)


sa = SavingsAccount(1001,"amit", 1000)
sa.withdraw("party", 1000)