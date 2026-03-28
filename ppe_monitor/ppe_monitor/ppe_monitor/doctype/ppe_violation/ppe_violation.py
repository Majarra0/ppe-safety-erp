import frappe
from frappe.model.document import Document


class PPEViolation(Document):
    def before_insert(self):
        if not self.violation_time:
            self.violation_time = frappe.utils.now_datetime()
