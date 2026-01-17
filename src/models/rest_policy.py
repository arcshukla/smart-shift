"""
Rest policy model
"""

from dataclasses import dataclass
from typing import Optional


@dataclass
class RestPolicy:
    """Defines mandatory rest periods after shifts"""
    minimum_rest_hours: int  # Minimum hours of rest required after any shift
    rest_after_24h_shift: Optional[int] = None  # Special rest for 24h shifts
    rest_after_16h_shift: Optional[int] = None  # Special rest for 16h shifts
    
    def get_rest_hours(self, shift_duration_hours: int) -> int:
        """Get required rest hours for a given shift duration"""
        if shift_duration_hours == 24 and self.rest_after_24h_shift:
            return self.rest_after_24h_shift
        if shift_duration_hours == 16 and self.rest_after_16h_shift:
            return self.rest_after_16h_shift
        return self.minimum_rest_hours
    
    def to_dict(self) -> dict:
        """Convert to dictionary"""
        return {
            'minimum_rest_hours': self.minimum_rest_hours,
            'rest_after_24h_shift': self.rest_after_24h_shift or '',
            'rest_after_16h_shift': self.rest_after_16h_shift or ''
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> 'RestPolicy':
        """Create from dictionary"""
        return cls(
            minimum_rest_hours=int(data.get('minimum_rest_hours', 8)),
            rest_after_24h_shift=int(data['rest_after_24h_shift']) if data.get('rest_after_24h_shift') else None,
            rest_after_16h_shift=int(data['rest_after_16h_shift']) if data.get('rest_after_16h_shift') else None
        )

