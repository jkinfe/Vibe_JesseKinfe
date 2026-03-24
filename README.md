# Simple Bank Application Backend

## Overview
This is a Python Flask backend for a simple banking system. It supports account creation, deposit, withdrawal, and transaction history, using a MySQL database.

## Features
- Create account
- View account details
- Deposit money
- Withdraw money
- View transaction history

## Tech Stack
- Python (Flask)
- SQLAlchemy ORM
- MySQL (see db_schema.sql)

## Setup
1. Install dependencies:
   ```
pip install -r requirements.txt
   ```
2. Set up MySQL and run the SQL in `db_schema.sql` to create tables.
3. Update `DATABASE_URL` in `app/db.py` if needed.
4. Run the app:
   ```
python -m app.main
   ```

## API Endpoints
- `POST /api/accounts` — Create account
- `GET /api/accounts/<id>` — Get account details
- `POST /api/accounts/<id>/deposit` — Deposit money
- `POST /api/accounts/<id>/withdraw` — Withdraw money
- `GET /api/accounts/<id>/transactions` — Transaction history

## Notes
- Business rules: Cannot withdraw more than balance, deposit must be positive, all transactions are recorded.
- See code for details on error handling and structure.
