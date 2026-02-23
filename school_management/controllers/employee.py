from odoo import http, fields
from odoo.http import request
import json

class EmployeeApi(http.Controller):

    @http.route("/biometric/punch", methods=["POST"], auth="none", type="http", csrf=False)
    def punch(self):
        try:
            payload = json.loads(request.httprequest.data.decode())
        except Exception:
            return request.make_json_response({'message': 'Invalid JSON payload'}, status=400)

        employee_id = payload.get("employee_id")
        if not employee_id:
            return request.make_json_response({'message': 'employee_id is required'}, status=400)

        # Use sudo() to bypass access rights and avoid related compute fields that rely on env.user
        employee = request.env['hr.employee'].sudo().browse(employee_id)
        if not employee.exists():
            return request.make_json_response({'message': 'The employee not found'}, status=404)

        attendance_obj = request.env['hr.attendance'].sudo()
        attendance_open = attendance_obj.search([
            ('employee_id', '=', employee.id),
            ('check_out', '=', False)
        ], limit=1)

        now = fields.Datetime.now()

        if attendance_open:
            # Use sudo() on write to avoid user access restrictions
            attendance_open.sudo().write({'check_out': now})
            return request.make_json_response({
                "status": "checked_out",
                "employee": employee.name or f"Employee #{employee.id}",

            }, status=200)
        else:
            new_attendance = attendance_obj.sudo().create({
                'employee_id': employee.id,
                'check_in': now,
            })
            return request.make_json_response({
                "status": "checked_in",
                "employee": employee.name or f"Employee #{employee.id}",

            }, status=200)

