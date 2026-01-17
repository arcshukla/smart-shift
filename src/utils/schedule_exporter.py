"""
Schedule export utilities
"""

from typing import List
from pathlib import Path
from ..models.schedule import Schedule, ScheduleEntry
from ..data.csv_handler import CSVHandler


class ScheduleExporter:
    """Exports schedules to CSV"""
    
    @staticmethod
    def export_to_csv(schedule: Schedule, file_path: str):
        """Export schedule to CSV file"""
        fieldnames = ['employee_id', 'shift_id', 'start_datetime', 'end_datetime']
        data = [entry.to_dict() for entry in schedule.entries]
        CSVHandler.write_csv(file_path, data, fieldnames)
    
    @staticmethod
    def print_schedule_summary(schedule: Schedule):
        """Print a human-readable summary of the schedule"""
        print(f"\nSchedule Period: {schedule.period_start.date()} to {schedule.period_end.date()}")
        print(f"Total Assignments: {len(schedule.entries)}")
        print("\nSchedule Entries:")
        print("-" * 80)
        
        # Group by date
        from collections import defaultdict
        by_date = defaultdict(list)
        for entry in schedule.entries:
            by_date[entry.start_datetime.date()].append(entry)
        
        for date in sorted(by_date.keys()):
            print(f"\n{date.strftime('%A, %B %d, %Y')}:")
            for entry in sorted(by_date[date], key=lambda e: e.start_datetime):
                start_str = entry.start_datetime.strftime('%H:%M')
                end_str = entry.end_datetime.strftime('%H:%M')
                print(f"  {start_str} - {end_str}: Employee {entry.employee_id} -> Shift {entry.shift_id}")

