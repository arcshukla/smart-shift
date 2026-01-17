"""
Application configuration
"""

from dataclasses import dataclass
from pathlib import Path
from typing import Optional
from ..models.rest_policy import RestPolicy


@dataclass
class AppConfig:
    """Application configuration"""
    data_directory: Path
    employees_csv: Path
    shifts_csv: Path
    rest_policy_csv: Path
    schedule_output_csv: Optional[Path] = None
    
    @classmethod
    def from_directory(cls, data_dir: str = "data") -> 'AppConfig':
        """Create configuration from data directory"""
        data_path = Path(data_dir)
        return cls(
            data_directory=data_path,
            employees_csv=data_path / "employees.csv",
            shifts_csv=data_path / "shifts.csv",
            rest_policy_csv=data_path / "rest_policy.csv",
            schedule_output_csv=data_path / "schedule.csv"
        )
    
    def ensure_directories(self):
        """Ensure all required directories exist"""
        self.data_directory.mkdir(parents=True, exist_ok=True)

