from marshmallow import Schema, fields, validate, ValidationError

def must_be_list_of_strings(val):
    if not isinstance(val, list):
        raise ValidationError("skills must be a list")
    for i in val:
        if not isinstance(i, str):
            raise ValidationError("skills must be a list of strings")

class EmployeeSchema(Schema):
    id = fields.Int(dump_only=True)
    name = fields.Str(required=True, validate=validate.Length(min=1))
    department = fields.Str(required=True)
    salary = fields.Float(required=True)
    role = fields.Str(required=True)
    skills = fields.List(fields.Str(), required=True, validate=must_be_list_of_strings)