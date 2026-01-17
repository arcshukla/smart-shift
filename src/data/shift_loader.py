"""
Shift data loader from CSV
"""

from typing import List
from pathlib import Path
from ..models.shift import Shift
from .csv_handler import CSVHandler


class ShiftLoader:
    """Loads shift data from CSV files"""
    
    @staticmethod
    def load_from_csv(file_path: str) -> List[Shift]:
        """Load shifts from CSV file"""
        rows = CSVHandler.read_csv(file_path)
        shifts = []
        
        for row in rows:
            try:
                shift = Shift.from_dict(row)
                shifts.append(shift)
            except Exception as e:
                print(f"Warning: Failed to load shift from row {row}: {e}")
                continue
        
        return shifts
    
    @staticmethod
    def save_to_csv(file_path: str, shifts: List[Shift]):
        """Save shifts to CSV file"""
        fieldnames = ['id', 'name', 'duration_hours', 'start_time', 'requirements']
        data = [shift.to_dict() for shift in shifts]
        CSVHandler.write_csv(file_path, data, fieldnames)

