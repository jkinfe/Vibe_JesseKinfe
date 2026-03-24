from app.models.account import Account
from sqlalchemy.orm import Session

class AccountRepository:
    def __init__(self, db: Session):
        self.db = db

    def create_account(self, user_id: int, account_type: str) -> Account:
        account = Account(user_id=user_id, account_type=account_type)
        self.db.add(account)
        self.db.commit()
        self.db.refresh(account)
        return account

    def get_account(self, account_id: int) -> Account:
        return self.db.query(Account).filter(Account.account_id == account_id).first()

    def update_account(self, account: Account):
        self.db.commit()
        self.db.refresh(account)
