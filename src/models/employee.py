"""
Employee model
"""

from dataclasses import dataclass
from typing import Set
from enum import Enum


class EmployeeType(Enum):
    """Employee type enumeration"""
    ADMIN = "admin"
    INTERN = "intern"
    POST_GRADUATE = "post graduate"


@dataclass
class Employee:
    """Represents an employee in the system"""
    id: str
    name: str
    employee_type: EmployeeType
    preferred_off_days: Set[str]  # Days of week: "Monday", "Tuesday", etc.
    
    def __post_init__(self):
        """Validate and normalize employee data"""
        if isinstance(self.employee_type, str):
            self.employee_type = EmployeeType(self.employee_type.lower())
        if isinstance(self.preferred_off_days, list):
            self.preferred_off_days = set(self.preferred_off_days)
    
    def to_dict(self) -> dict:
        """Convert employee to dictionary"""
        return {
            'id': self.id,
            'name': self.name,
            'employee_type': self.employee_type.value,
            'preferred_off_days': ','.join(sorted(self.preferred_off_days))
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> 'Employee':
        """Create employee from dictionary"""
        preferred_off_days = data.get('preferred_off_days', '')
        if preferred_off_days:
            preferred_off_days = set(day.strip() for day in preferred_off_days.split(','))
        else:
            preferred_off_days = set()
        
        return cls(
            id=str(data['id']),
            name=data['name'],
            employee_type=EmployeeType(data['employee_type'].lower()),
            preferred_off_days=preferred_off_days
        )

