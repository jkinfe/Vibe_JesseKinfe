from flask import Flask, request, jsonify
from repository import get_all_employees, create_employee

app = Flask(__name__)

# Simple DTO/schema validation
def validate_employee(data):
    errors = []
    if not isinstance(data, dict):
        errors.append("Invalid data format.")
        return errors
    if "name" not in data or not isinstance(data["name"], str) or not data["name"].strip():
        errors.append("Name is required and must be a non-empty string.")
    if "department" not in data or not isinstance(data["department"], str) or not data["department"].strip():
        errors.append("Department is required and must be a non-empty string.")
    if "salary" not in data:
        errors.append("Salary is required.")
    else:
        try:
            float(data["salary"])
        except Exception:
            errors.append("Salary must be a number.")
    return errors

@app.route("/employees", methods=["GET"])
def get_employees():
    employees = get_all_employees()
    return jsonify([
        {
            "id": e.id,
            "name": e.name,
            "department": e.department,
            "salary": float(e.salary)
        } for e in employees
    ])

@app.route("/employees", methods=["POST"])
def add_employee():
    data = request.json
    errors = validate_employee(data)
    if errors:
        return jsonify({"errors": errors}), 400
    emp = create_employee(
        data["name"].strip(),
        data["department"].strip(),
        float(data["salary"])
    )
    if emp is None:
        return jsonify({"error": "Failed to create employee."}), 500
    return jsonify({"id": emp.id}), 201

if __name__ == "__main__":
    app.run(debug=True)
