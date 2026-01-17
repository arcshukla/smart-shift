"""
Employee data loader from CSV
"""

from typing import List
from pathlib import Path
from ..models.employee import Employee
from .csv_handler import CSVHandler


class EmployeeLoader:
    """Loads employee data from CSV files"""
    
    @staticmethod
    def load_from_csv(file_path: str) -> List[Employee]:
        """Load employees from CSV file"""
        rows = CSVHandler.read_csv(file_path)
        employees = []
        
        for row in rows:
            try:
                employee = Employee.from_dict(row)
                employees.append(employee)
            except Exception as e:
                print(f"Warning: Failed to load employee from row {row}: {e}")
                continue
        
        return employees
    
    @staticmethod
    def save_to_csv(file_path: str, employees: List[Employee]):
        """Save employees to CSV file"""
        fieldnames = ['id', 'name', 'employee_type', 'preferred_off_days']
        data = [emp.to_dict() for emp in employees]
        CSVHandler.write_csv(file_path, data, fieldnames)

