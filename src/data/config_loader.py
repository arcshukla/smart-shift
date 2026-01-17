"""
Configuration loader from CSV
"""

from pathlib import Path
from ..models.rest_policy import RestPolicy
from .csv_handler import CSVHandler


class ConfigLoader:
    """Loads configuration data from CSV files"""
    
    @staticmethod
    def load_rest_policy_from_csv(file_path: str) -> RestPolicy:
        """Load rest policy from CSV file"""
        rows = CSVHandler.read_csv(file_path)
        
        if not rows:
            # Return default policy if file is empty
            return RestPolicy(minimum_rest_hours=8)
        
        # Use first row as the policy configuration
        return RestPolicy.from_dict(rows[0])
    
    @staticmethod
    def save_rest_policy_to_csv(file_path: str, policy: RestPolicy):
        """Save rest policy to CSV file"""
        fieldnames = ['minimum_rest_hours', 'rest_after_24h_shift', 'rest_after_16h_shift']
        data = [policy.to_dict()]
        CSVHandler.write_csv(file_path, data, fieldnames)

