from .models import Employee  # ✅ Import your model

class EmployeeService:
    def __init__(self, db_session):
        self.db_session = db_session

    def create_employee(self, **kwargs):
        employee = Employee(**kwargs)
        self.db_session.add(employee)
        self.db_session.commit()
        return employee

    def list_employees(self):
        return self.db_session.query(Employee).all()

    def get_employee(self, emp_id):
        return self.db_session.query(Employee).get(emp_id)

    def update_employee(self, emp_id, **kwargs):
        emp = self.get_employee(emp_id)
        if not emp:
            return None
        for key, value in kwargs.items():
            setattr(emp, key, value)
        self.db_session.commit()
        return emp

    def delete_employee(self, emp_id):
        emp = self.get_employee(emp_id)
        if not emp:
            return False
        self.db_session.delete(emp)
        self.db_session.commit()
        return True
