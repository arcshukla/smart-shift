"""
Quick test to verify all imports work correctly
"""

try:
    print("Testing imports...")
    from smartshift.config.app_config import AppConfig
    print("✓ Config imported")
    
    from smartshift.data.employee_loader import EmployeeLoader
    print("✓ EmployeeLoader imported")
    
    from smartshift.data.shift_loader import ShiftLoader
    print("✓ ShiftLoader imported")
    
    from smartshift.data.config_loader import ConfigLoader
    print("✓ ConfigLoader imported")
    
    from smartshift.scheduler.shift_scheduler import ShiftScheduler
    print("✓ ShiftScheduler imported")
    
    from smartshift.utils.schedule_exporter import ScheduleExporter
    print("✓ ScheduleExporter imported")
    
    print("\nAll imports successful! ✓")
    
except ImportError as e:
    print(f"\n✗ Import error: {e}")
    import traceback
    traceback.print_exc()

