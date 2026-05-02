import json

class BankAccount(object):
    """Base bank account class"""
    
    def __init__(self, name, balance=0):
        self._name = name
        self._balance = balance
        self._history = []

    @property
    def name(self):
        return self._name
    
    @property
    def balance(self):
        return self._balance
    
    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("amount must be greater than 0")
        self._balance += amount
        self._history.append(f"+{amount}")
        return f"Deposited {amount}, balance: {self._balance}"

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("amount must be greater than 0")
        if amount > self._balance:
            raise ValueError("Insufficient funds")
        self._balance -= amount
        self._history.append(f"-{amount}")
        return f"Withdrawn {amount}, balance: {self._balance}"

    def transfer(self, other_account, amount):
        if not isinstance(other_account, BankAccount):
            raise ValueError("Recipient account not found")
        if amount <= 0:
            raise ValueError("Amount must be greater than 0")
        if amount > self._balance:
            raise ValueError("Insufficient funds")
    
        self._balance -= amount
        other_account._balance += amount  
        
        self._history.append(f"transfer -{amount} to {other_account.name}")
        other_account._history.append(f"transfer +{amount} from {self._name}")
        
        return f"Transferred {amount} to {other_account.name}"
    
    def account_type(self):
        return "Standard"
    
    def to_dict(self):
        return {
            "type": self.account_type(),
            "name": self._name,
            "balance": self._balance,
            "history": self._history
        }
    
    @classmethod
    def from_dict(cls, data):
        account = cls(data["name"], data["balance"])
        account._history = data["history"]
        return account


class SavingsAccount(BankAccount):
    """Savings account with interest"""
    
    interest_rate = 0.05

    def account_type(self):
        return "Savings"

    def apply_interest(self):
        interest = self._balance * self.interest_rate
        self._balance += interest
        self._history.append(f"Interest: +{interest:.2f}")
        return f"Interest applied: {interest:.2f}"
    
    def to_dict(self):
        data = super().to_dict()
        data["type"] = "Savings"
        return data


class CreditAccount(BankAccount):
    """Credit account with limit"""
    
    def __init__(self, name, balance=0, credit_limit=1000):
        super().__init__(name, balance)
        self._credit_limit = credit_limit
    
    def account_type(self):
        return "Credit"

    @property
    def available_funds(self):
        return self._balance + self._credit_limit
    
    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("amount must be greater than 0")
        if amount > self.available_funds:
            raise ValueError("Credit limit exceeded")
        self._balance -= amount
        self._history.append(f"-{amount} (credit)")
        return f"Withdrawn: {amount}, balance: {self._balance}"
    
    def to_dict(self):
        data = super().to_dict()
        data["type"] = "Credit"
        data["credit_limit"] = self._credit_limit
        return data
    
    @classmethod
    def from_dict(cls, data):
        account = cls(data["name"], data["balance"], data.get("credit_limit", 1000))
        account._history = data["history"]
        return account