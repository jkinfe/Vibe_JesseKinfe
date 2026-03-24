from app.models.transaction import Transaction
from sqlalchemy.orm import Session

class TransactionRepository:
    def __init__(self, db: Session):
        self.db = db

    def create_transaction(self, account_id: int, txn_type: str, amount: float) -> Transaction:
        txn = Transaction(account_id=account_id, txn_type=txn_type, amount=amount)
        self.db.add(txn)
        self.db.commit()
        self.db.refresh(txn)
        return txn

    def get_transactions(self, account_id: int):
        return self.db.query(Transaction).filter(Transaction.account_id == account_id).order_by(Transaction.created_at.desc()).all()
