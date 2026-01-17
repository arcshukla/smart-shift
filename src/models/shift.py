"""
Shift model
"""

from dataclasses import dataclass
from typing import Dict, Optional, List
from datetime import datetime, timedelta


@dataclass
class ShiftRequirement:
    """Defines how many workers of each type are required for a shift"""
    employee_type: str  # "admin", "intern", "Post graduate"
    required_count: int
    
    def to_dict(self) -> dict:
        """Convert to dictionary"""
        return {
            'employee_type': self.employee_type,
            'required_count': self.required_count
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> 'ShiftRequirement':
        """Create from dictionary"""
        return cls(
            employee_type=data['employee_type'],
            required_count=int(data['required_count'])
        )


@dataclass
class Shift:
    """Represents a shift configuration"""
    id: str
    name: str
    duration_hours: int  # 4, 8, 16, 24
    start_time: Optional[str] = None  # Format: "HH:MM" (e.g., "09:00")
    requirements: Optional[Dict[str, int]] = None  # {employee_type: count}
    
    def __post_init__(self):
        """Normalize shift data"""
        if self.requirements is None:
            self.requirements = {}
        # Convert requirements dict to use lowercase keys
        self.requirements = {
            k.lower(): v for k, v in self.requirements.items()
        }
    
    def get_requirements_list(self) -> List[ShiftRequirement]:
        """Get requirements as a list"""
        return [
            ShiftRequirement(employee_type=emp_type, required_count=count)
            for emp_type, count in self.requirements.items()
        ]
    
    def set_requirements_from_list(self, requirements: List[ShiftRequirement]):
        """Set requirements from a list"""
        self.requirements = {
            req.employee_type.lower(): req.required_count
            for req in requirements
        }
    
    def to_dict(self) -> dict:
        """Convert shift to dictionary"""
        return {
            'id': self.id,
            'name': self.name,
            'duration_hours': self.duration_hours,
            'start_time': self.start_time or '',
            'requirements': ';'.join([
                f"{k}:{v}" for k, v in self.requirements.items()
            ])
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> 'Shift':
        """Create shift from dictionary"""
        requirements = {}
        req_str = data.get('requirements', '')
        if req_str:
            for req in req_str.split(';'):
                if ':' in req:
                    emp_type, count = req.split(':', 1)
                    requirements[emp_type.strip()] = int(count.strip())
        
        return cls(
            id=str(data['id']),
            name=data['name'],
            duration_hours=int(data['duration_hours']),
            start_time=data.get('start_time', ''),
            requirements=requirements
        )

