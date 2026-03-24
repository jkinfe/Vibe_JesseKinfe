from flask import Blueprint, request, jsonify
from sqlalchemy.orm import Session
from app.services.account_service import AccountService
from app.models.base import Base
from app.models.user import User
from app.models.account import Account
from app.models.transaction import Transaction
from app.repositories.user_repository import UserRepository
from app.repositories.account_repository import AccountRepository
from app.repositories.transaction_repository import TransactionRepository
from app.db import get_db

account_bp = Blueprint('account_bp', __name__)

@account_bp.route('/api/accounts', methods=['POST'])
def create_account():
    db = get_db()
    data = request.get_json()
    user_id = data.get('userId')
    account_type = data.get('accountType')
    service = AccountService(db)
    try:
        account = service.create_account(user_id, account_type)
        user = UserRepository(db).get_user(user_id)
        return jsonify({
            'accountId': account.account_id,
            'userName': user.name,
            'balance': float(account.balance)
        }), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@account_bp.route('/api/accounts/<int:account_id>', methods=['GET'])
def get_account(account_id):
    db = get_db()
    service = AccountService(db)
    account = service.get_account(account_id)
    if not account:
        return jsonify({'error': 'Account not found'}), 404
    user = UserRepository(db).get_user(account.user_id)
    return jsonify({
        'accountId': account.account_id,
        'userName': user.name,
        'balance': float(account.balance)
    })

@account_bp.route('/api/accounts/<int:account_id>/deposit', methods=['POST'])
def deposit(account_id):
    db = get_db()
    data = request.get_json()
    amount = data.get('amount')
    service = AccountService(db)
    try:
        account = service.deposit(account_id, amount)
        user = UserRepository(db).get_user(account.user_id)
        return jsonify({
            'accountId': account.account_id,
            'userName': user.name,
            'balance': float(account.balance)
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@account_bp.route('/api/accounts/<int:account_id>/withdraw', methods=['POST'])
def withdraw(account_id):
    db = get_db()
    data = request.get_json()
    amount = data.get('amount')
    service = AccountService(db)
    try:
        account = service.withdraw(account_id, amount)
        user = UserRepository(db).get_user(account.user_id)
        return jsonify({
            'accountId': account.account_id,
            'userName': user.name,
            'balance': float(account.balance)
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@account_bp.route('/api/accounts/<int:account_id>/transactions', methods=['GET'])
def get_transactions(account_id):
    db = get_db()
    service = AccountService(db)
    txns = service.get_transactions(account_id)
    return jsonify([
        {
            'type': txn.txn_type,
            'amount': float(txn.amount),
            'date': txn.created_at.strftime('%Y-%m-%d')
        } for txn in txns
    ])
