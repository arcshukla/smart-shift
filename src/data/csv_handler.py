"""
Base CSV handler
"""

import csv
from typing import List, Dict, Optional
from pathlib import Path


class CSVHandler:
    """Base class for CSV file operations"""
    
    @staticmethod
    def read_csv(file_path: str) -> List[Dict[str, str]]:
        """Read CSV file and return list of dictionaries"""
        file_path = Path(file_path)
        if not file_path.exists():
            raise FileNotFoundError(f"CSV file not found: {file_path}")
        
        with open(file_path, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            return list(reader)
    
    @staticmethod
    def write_csv(file_path: str, data: List[Dict], fieldnames: List[str]):
        """Write data to CSV file"""
        file_path = Path(file_path)
        file_path.parent.mkdir(parents=True, exist_ok=True)
        
        with open(file_path, 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(data)

