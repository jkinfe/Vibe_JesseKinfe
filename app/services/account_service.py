from app.repositories.account_repository import AccountRepository
from app.repositories.transaction_repository import TransactionRepository
from app.repositories.user_repository import UserRepository
from app.models.account import Account
from app.models.transaction import Transaction
from sqlalchemy.orm import Session

class AccountService:
    def __init__(self, db: Session):
        self.account_repo = AccountRepository(db)
        self.transaction_repo = TransactionRepository(db)
        self.user_repo = UserRepository(db)

    def create_account(self, user_id: int, account_type: str) -> Account:
        user = self.user_repo.get_user(user_id)
        if not user:
            raise ValueError('User not found')
        return self.account_repo.create_account(user_id, account_type)

    def get_account(self, account_id: int) -> Account:
        return self.account_repo.get_account(account_id)

    def deposit(self, account_id: int, amount: float) -> Account:
        if amount <= 0:
            raise ValueError('Deposit amount must be positive')
        account = self.account_repo.get_account(account_id)
        if not account:
            raise ValueError('Account not found')
        account.balance += amount
        self.account_repo.update_account(account)
        self.transaction_repo.create_transaction(account_id, 'DEPOSIT', amount)
        return account

    def withdraw(self, account_id: int, amount: float) -> Account:
        if amount <= 0:
            raise ValueError('Withdraw amount must be positive')
        account = self.account_repo.get_account(account_id)
        if not account:
            raise ValueError('Account not found')
        if account.balance < amount:
            raise ValueError('Insufficient balance')
        account.balance -= amount
        self.account_repo.update_account(account)
        self.transaction_repo.create_transaction(account_id, 'WITHDRAW', amount)
        return account

    def get_transactions(self, account_id: int):
        return self.transaction_repo.get_transactions(account_id)
