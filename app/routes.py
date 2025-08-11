from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required
from .schemas import EmployeeSchema
from .services import EmployeeService
from .extensions import db

employees_bp = Blueprint("employees", __name__)
schema = EmployeeSchema()
service = EmployeeService(db.session)

@employees_bp.route("", methods=["POST"])
@jwt_required()
def create_employee():
    body = request.get_json() or {}
    errors = schema.validate(body)
    if errors:
        return jsonify({"errors": errors}), 400
    emp = service.create_employee(**body)
    return jsonify(emp.to_dict()), 201

@employees_bp.route("", methods=["GET"])
@jwt_required()
def list_employees():
    return jsonify([e.to_dict() for e in service.list_employees()]), 200

@employees_bp.route("/<int:emp_id>", methods=["GET"])
@jwt_required()
def get_employee(emp_id):
    emp = service.get_employee(emp_id)
    if not emp:
        return jsonify({"msg": "Not found"}), 404
    return jsonify(emp.to_dict()), 200

@employees_bp.route("/<int:emp_id>", methods=["PUT"])
@jwt_required()
def update_employee(emp_id):
    body = request.get_json() or {}
    emp = service.update_employee(emp_id, **body)
    if not emp:
        return jsonify({"msg": "Not found"}), 404
    return jsonify(emp.to_dict()), 200

@employees_bp.route("/<int:emp_id>", methods=["DELETE"])
@jwt_required()
def delete_employee(emp_id):
    ok = service.delete_employee(emp_id)
    if not ok:
        return jsonify({"msg": "Not found"}), 404
    return jsonify({"msg": "Deleted"}), 200