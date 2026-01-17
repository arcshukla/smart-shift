"""
Shift scheduling algorithm
"""

from typing import List, Dict, Set
from datetime import datetime, timedelta
from collections import defaultdict

from ..models.employee import Employee, EmployeeType
from ..models.shift import Shift
from ..models.schedule import Schedule, ScheduleEntry
from ..models.rest_policy import RestPolicy


class ShiftScheduler:
    """Generates schedules based on employees, shifts, and policies"""
    
    def __init__(self, rest_policy: RestPolicy):
        """Initialize scheduler with rest policy"""
        self.rest_policy = rest_policy
        self.shift_lookup: Dict[str, Shift] = {}  # For quick shift lookup by ID
    
    def generate_schedule(
        self,
        employees: List[Employee],
        shifts: List[Shift],
        start_date: datetime,
        end_date: datetime
    ) -> Schedule:
        """
        Generate a schedule for the given period
        
        Args:
            employees: List of available employees
            shifts: List of shift configurations
            start_date: Start of scheduling period
            end_date: End of scheduling period
        
        Returns:
            Schedule object with all assignments
        """
        schedule = Schedule(period_start=start_date, period_end=end_date)
        
        # Build shift lookup for rest policy calculations
        self.shift_lookup = {shift.id: shift for shift in shifts}
        
        # Group employees by type
        employees_by_type = defaultdict(list)
        for emp in employees:
            employees_by_type[emp.employee_type.value.lower()].append(emp)
        
        # Generate shift instances for each day
        current_date = start_date.date()
        end_date_only = end_date.date()
        
        while current_date <= end_date_only:
            # Schedule shifts for this day
            for shift in shifts:
                self._schedule_shift_for_day(
                    schedule, shift, current_date, employees_by_type, employees
                )
            
            current_date += timedelta(days=1)
        
        return schedule
    
    def _schedule_shift_for_day(
        self,
        schedule: Schedule,
        shift: Shift,
        date: datetime.date,
        employees_by_type: Dict[str, List[Employee]],
        all_employees: List[Employee]
    ):
        """Schedule a specific shift for a specific day"""
        # Calculate shift start and end times
        shift_start = self._get_shift_start_datetime(date, shift)
        shift_end = shift_start + timedelta(hours=shift.duration_hours)
        
        # Get required employees for this shift
        requirements = shift.requirements or {}
        
        # Track assigned employees for this shift
        assigned_employees = []
        
        for emp_type, required_count in requirements.items():
            emp_type_lower = emp_type.lower()
            available_employees = employees_by_type.get(emp_type_lower, [])
            
            # Filter employees who can work this shift
            eligible_employees = self._get_eligible_employees(
                available_employees,
                shift_start,
                schedule,
            date,
            shift.duration_hours
            )
            
            # Assign required number of employees
            assigned = self._assign_employees(
                eligible_employees,
                required_count,
                shift_start,
                shift_end,
                schedule
            )
            
            assigned_employees.extend(assigned)
        
        # Create schedule entries
        for emp in assigned_employees:
            entry = ScheduleEntry(
                employee_id=emp.id,
                shift_id=shift.id,
                start_datetime=shift_start,
                end_datetime=shift_end
            )
            schedule.add_entry(entry)
    
    def _get_shift_start_datetime(self, date: datetime.date, shift: Shift) -> datetime:
        """Get the start datetime for a shift on a given date"""
        if shift.start_time:
            try:
                hour, minute = map(int, shift.start_time.split(':'))
                return datetime.combine(date, datetime.min.time().replace(hour=hour, minute=minute))
            except:
                pass
        
        # Default to 00:00 if no start time specified
        return datetime.combine(date, datetime.min.time())
    
    def _get_eligible_employees(
        self,
        employees: List[Employee],
        shift_start: datetime,
        schedule: Schedule,
        date: datetime.date,
        shift_duration_hours: int
    ) -> List[Employee]:
        """Get employees eligible to work this shift"""
        eligible = []
        day_name = date.strftime("%A")  # "Monday", "Tuesday", etc.
        
        for emp in employees:
            # Check preferred off days
            if day_name in emp.preferred_off_days:
                continue
            
            # Check rest policy - ensure employee has sufficient rest
            if not self._has_sufficient_rest(emp, shift_start, schedule, shift_duration_hours):
                continue
            
            eligible.append(emp)
        
        return eligible
    
    def _has_sufficient_rest(
        self,
        employee: Employee,
        shift_start: datetime,
        schedule: Schedule,
        current_shift_duration: int
    ) -> bool:
        """Check if employee has sufficient rest before this shift"""
        # Get employee's previous shifts
        employee_entries = schedule.get_entries_for_employee(employee.id)
        
        if not employee_entries:
            return True  # No previous shifts, can work
        
        # Find the most recent shift end time
        most_recent_end = max(entry.end_datetime for entry in employee_entries)
        
        # Calculate rest period
        rest_period = (shift_start - most_recent_end).total_seconds() / 3600  # hours
        
        # Get required rest based on the most recent shift duration
        most_recent_entry = max(employee_entries, key=lambda e: e.end_datetime)
        
        # Look up the shift to get its duration
        shift = self.shift_lookup.get(most_recent_entry.shift_id)
        if shift:
            shift_duration = shift.duration_hours
        else:
            # Fallback: calculate from entry times
            shift_duration = int((most_recent_entry.end_datetime - most_recent_entry.start_datetime).total_seconds() / 3600)
        
        required_rest = self.rest_policy.get_rest_hours(shift_duration)
        
        return rest_period >= required_rest
    
    def _assign_employees(
        self,
        eligible_employees: List[Employee],
        required_count: int,
        shift_start: datetime,
        shift_end: datetime,
        schedule: Schedule
    ) -> List[Employee]:
        """Assign employees to a shift, trying to balance workload"""
        if len(eligible_employees) < required_count:
            print(f"Warning: Only {len(eligible_employees)} eligible employees available, "
                  f"but {required_count} required")
        
        # Simple assignment: take first N eligible employees
        # In a more sophisticated version, we could balance workload
        assigned = eligible_employees[:required_count]
        
        return assigned

