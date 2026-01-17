"""
Schedule model
"""

from dataclasses import dataclass
from typing import List, Optional
from datetime import datetime, timedelta


@dataclass
class ScheduleEntry:
    """Represents a single scheduled shift assignment"""
    employee_id: str
    shift_id: str
    start_datetime: datetime
    end_datetime: datetime
    
    def to_dict(self) -> dict:
        """Convert to dictionary"""
        return {
            'employee_id': self.employee_id,
            'shift_id': self.shift_id,
            'start_datetime': self.start_datetime.isoformat(),
            'end_datetime': self.end_datetime.isoformat()
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> 'ScheduleEntry':
        """Create from dictionary"""
        return cls(
            employee_id=data['employee_id'],
            shift_id=data['shift_id'],
            start_datetime=datetime.fromisoformat(data['start_datetime']),
            end_datetime=datetime.fromisoformat(data['end_datetime'])
        )


@dataclass
class Schedule:
    """Represents a complete schedule"""
    entries: List[ScheduleEntry]
    period_start: datetime
    period_end: datetime
    
    def __init__(self, period_start: datetime, period_end: datetime, entries: Optional[List[ScheduleEntry]] = None):
        self.period_start = period_start
        self.period_end = period_end
        self.entries = entries or []
    
    def add_entry(self, entry: ScheduleEntry):
        """Add a schedule entry"""
        self.entries.append(entry)
    
    def get_entries_for_employee(self, employee_id: str) -> List[ScheduleEntry]:
        """Get all entries for a specific employee"""
        return [e for e in self.entries if e.employee_id == employee_id]
    
    def get_entries_for_shift(self, shift_id: str) -> List[ScheduleEntry]:
        """Get all entries for a specific shift"""
        return [e for e in self.entries if e.shift_id == shift_id]
    
    def get_entries_for_date(self, date: datetime) -> List[ScheduleEntry]:
        """Get all entries for a specific date"""
        target_date = date.date()
        return [
            e for e in self.entries
            if e.start_datetime.date() == target_date
        ]
    
    def to_dict(self) -> dict:
        """Convert to dictionary"""
        return {
            'period_start': self.period_start.isoformat(),
            'period_end': self.period_end.isoformat(),
            'entries': [e.to_dict() for e in self.entries]
        }

