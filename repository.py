from models import Employee
from database import SessionLocal


def get_all_employees():
    db = SessionLocal()
    try:
        employees = db.query(Employee).all()
        return employees
    except Exception as e:
        print(f"Error fetching employees: {e}")
        return []
    finally:
        db.close()

def create_employee(name, department, salary):
    db = SessionLocal()
    try:
        emp = Employee(name=name, department=department, salary=salary)
        db.add(emp)
        db.commit()
        db.refresh(emp)
        return emp
    except Exception as e:
        db.rollback()
        print(f"Error creating employee: {e}")
        return None
    finally:
        db.close()
