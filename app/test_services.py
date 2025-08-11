from app.services import EmployeeService

def test_create_and_get_employee(db):
    svc = EmployeeService(db.session)
    emp = svc.create_employee("Alice", "IT", 70000.0, "Engineer", ["Python", "Flask"])
    got = svc.get_employee(emp.id)
    assert got.name == "Alice"

def test_list_employees(db):
    svc = EmployeeService(db.session)
    svc.create_employee("A", "IT", 1000, "X", ["a"])
    svc.create_employee("B", "IT", 2000, "Y", ["b"])
    assert len(svc.list_employees()) == 2

def test_update_employee(db):
    svc = EmployeeService(db.session)
    emp = svc.create_employee("C", "HR", 500, "H", ["c"])
    updated = svc.update_employee(emp.id, name="C2", salary=600)
    assert updated.name == "C2"

def test_delete_employee(db):
    svc = EmployeeService(db.session)
    emp = svc.create_employee("D", "Ops", 400, "O", ["d"])
    assert svc.delete_employee(emp.id) is True