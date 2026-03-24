from flask import Flask
from app.controllers.account_controller import account_bp
from app.models.base import Base
from app.db import engine


app = Flask(__name__)
app.register_blueprint(account_bp)

@app.before_request
def create_tables():
    Base.metadata.create_all(bind=engine)

if __name__ == '__main__':
    app.run(debug=True)
