from .extensions import db
from sqlalchemy import Column, Integer, String, Float
from sqlalchemy.dialects.sqlite import JSON as SQLiteJSON

try:
    from sqlalchemy import JSON
except Exception:
    JSON = SQLiteJSON

class Employee(db.Model):
    _tablename_ = "employees"
    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(120), nullable=False)
    department = Column(String(120), nullable=False)
    salary = Column(Float, nullable=False)
    role = Column(String(80), nullable=False)
    skills = Column(JSON, nullable=False, default=[])

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "department": self.department,
            "salary": self.salary,
            "role": self.role,
            "skills": self.skills or []
        }