# SmartShift - Employee Scheduling Application

A Python-based employee scheduling application that automatically generates rosters based on configurable shifts, employee preferences, and rest policies.

## Features

- **Configurable Shift Types**: Support for 4, 8, 16, and 24-hour shifts
- **Employee Preferences**: Employees can specify preferred off days
- **Multiple Employee Types**: Support for admin, intern, and Post graduate employees
- **Shift Requirements**: Admins can define how many workers of each type are needed per shift
- **Rest Policy Enforcement**: Mandatory rest periods after shifts (configurable by shift duration)
- **CSV-Based Data**: All data stored in CSV files for easy editing
- **Componentized Architecture**: Highly modular design ready for UI expansion

## Project Structure

```
SmartShift/
├── smartshift/              # Main application package
│   ├── models/             # Data models
│   │   ├── employee.py     # Employee model
│   │   ├── shift.py        # Shift model
│   │   ├── schedule.py     # Schedule model
│   │   └── rest_policy.py  # Rest policy model
│   ├── data/               # CSV data handlers
│   │   ├── csv_handler.py
│   │   ├── employee_loader.py
│   │   ├── shift_loader.py
│   │   └── config_loader.py
│   ├── config/             # Configuration management
│   │   └── app_config.py
│   ├── scheduler/          # Scheduling algorithms
│   │   └── shift_scheduler.py
│   └── utils/              # Utility functions
│       └── schedule_exporter.py
├── data/                   # CSV data files
│   ├── employees.csv       # Employee data
│   ├── shifts.csv          # Shift configurations
│   ├── rest_policy.csv     # Rest policy configuration
│   └── schedule.csv        # Generated schedule (output)
├── main.py                 # Application entry point
├── requirements.txt        # Python dependencies
└── README.md              # This file
```

## Installation

1. Ensure you have Python 3.7 or higher installed
2. No external dependencies required (uses only Python standard library)

## Usage

### 1. Prepare Your Data Files

Place your CSV files in the `data/` directory:

#### `data/employees.csv`
Format:
```csv
id,name,employee_type,preferred_off_days
EMP001,John Smith,admin,Monday
EMP002,Jane Doe,intern,Saturday,Sunday
EMP003,Bob Johnson,Post graduate,Friday
```

- `id`: Unique employee identifier
- `name`: Employee name
- `employee_type`: One of: `admin`, `intern`, `Post graduate`
- `preferred_off_days`: Comma-separated list of days (e.g., "Monday,Friday")

#### `data/shifts.csv`
Format:
```csv
id,name,duration_hours,start_time,requirements
SHIFT001,Morning 8H,8,09:00,admin:1;intern:2
SHIFT002,Afternoon 8H,8,14:00,admin:1;Post graduate:1;intern:1
```

- `id`: Unique shift identifier
- `name`: Shift name
- `duration_hours`: Shift duration (4, 8, 16, or 24)
- `start_time`: Start time in HH:MM format (optional)
- `requirements`: Semicolon-separated list of `employee_type:count` pairs

#### `data/rest_policy.csv`
Format:
```csv
minimum_rest_hours,rest_after_24h_shift,rest_after_16h_shift
8,24,12
```

- `minimum_rest_hours`: Default minimum rest hours after any shift
- `rest_after_24h_shift`: Special rest hours after 24-hour shifts (optional)
- `rest_after_16h_shift`: Special rest hours after 16-hour shifts (optional)

### 2. Run the Application

```bash
python main.py
```

The application will:
1. Load employees, shifts, and rest policy from CSV files
2. Generate a schedule for the next 7 days
3. Export the schedule to `data/schedule.csv`
4. Print a summary to the console

## Sample Data

Sample CSV files are included in the `data/` directory to help you get started. You can modify these files or replace them with your own data.

## How It Works

1. **Data Loading**: The application reads employee, shift, and policy data from CSV files
2. **Schedule Generation**: For each day in the scheduling period:
   - For each shift configuration:
     - Finds eligible employees (not on preferred off days, with sufficient rest)
     - Assigns required number of employees by type
     - Creates schedule entries
3. **Rest Policy Enforcement**: Before assigning an employee to a shift, the system checks:
   - The employee's most recent shift end time
   - The required rest period based on the previous shift duration
   - Ensures sufficient time has passed
4. **Output**: Generated schedule is exported to CSV and displayed

## Configuration

The application is highly configurable:

- **Shift Types**: Add any duration (4, 8, 16, 24 hours or custom)
- **Employee Types**: Extend the `EmployeeType` enum in `models/employee.py`
- **Rest Policies**: Configure different rest requirements for different shift durations
- **Scheduling Period**: Modify `start_date` and `end_date` in `main.py`

## Future Enhancements

The application is designed to be easily extended with:
- Web UI (Flask/Django)
- Database integration
- User authentication
- Advanced scheduling algorithms (workload balancing, fairness)
- Shift swapping requests
- Reporting and analytics

## License

This project is provided as-is for scheduling purposes.

