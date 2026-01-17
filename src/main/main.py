"""
SmartShift - Main Entry Point
Employee Scheduling Application
"""

import sys
from datetime import datetime, timedelta
from pathlib import Path

from smartshift.config.app_config import AppConfig
from smartshift.data.employee_loader import EmployeeLoader
from smartshift.data.shift_loader import ShiftLoader
from smartshift.data.config_loader import ConfigLoader
from smartshift.scheduler.shift_scheduler import ShiftScheduler
from smartshift.utils.schedule_exporter import ScheduleExporter


def main():
    """Main application entry point"""
    print("=" * 80)
    print("SmartShift - Employee Scheduling Application")
    print("=" * 80)
    
    # Load configuration
    config = AppConfig.from_directory("data")
    config.ensure_directories()
    
    # Check if CSV files exist
    if not config.employees_csv.exists():
        print(f"\nError: Employees CSV not found at {config.employees_csv}")
        print("Please create the CSV file or check the path.")
        sys.exit(1)
    
    if not config.shifts_csv.exists():
        print(f"\nError: Shifts CSV not found at {config.shifts_csv}")
        print("Please create the CSV file or check the path.")
        sys.exit(1)
    
    if not config.rest_policy_csv.exists():
        print(f"\nError: Rest Policy CSV not found at {config.rest_policy_csv}")
        print("Please create the CSV file or check the path.")
        sys.exit(1)
    
    # Load data
    print("\nLoading data...")
    try:
        employees = EmployeeLoader.load_from_csv(str(config.employees_csv))
        print(f"  Loaded {len(employees)} employees")
        
        shifts = ShiftLoader.load_from_csv(str(config.shifts_csv))
        print(f"  Loaded {len(shifts)} shifts")
        
        rest_policy = ConfigLoader.load_rest_policy_from_csv(str(config.rest_policy_csv))
        print(f"  Loaded rest policy: {rest_policy.minimum_rest_hours} hours minimum")
    except Exception as e:
        print(f"\nError loading data: {e}")
        sys.exit(1)
    
    # Generate schedule
    print("\nGenerating schedule...")
    
    # Default to next 7 days, but can be configured
    start_date = datetime.now().replace(hour=0, minute=0, second=0, microsecond=0)
    end_date = start_date + timedelta(days=7)
    
    scheduler = ShiftScheduler(rest_policy)
    schedule = scheduler.generate_schedule(employees, shifts, start_date, end_date)
    
    print(f"  Generated {len(schedule.entries)} schedule entries")
    
    # Export schedule
    if config.schedule_output_csv:
        print(f"\nExporting schedule to {config.schedule_output_csv}...")
        ScheduleExporter.export_to_csv(schedule, str(config.schedule_output_csv))
        print("  Schedule exported successfully!")
    
    # Print summary
    ScheduleExporter.print_schedule_summary(schedule)
    
    print("\n" + "=" * 80)
    print("Schedule generation complete!")
    print("=" * 80)


if __name__ == "__main__":
    main()

