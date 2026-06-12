# Hospital Operating Room Scheduler

A Python-based desktop application for managing and scheduling hospital operating room (OR) surgeries. The system combines a priority-based scheduling algorithm with a MySQL database backend and a Tkinter graphical user interface.

## Features

- Schedule surgeries across multiple operating rooms using a least-busy-room allocation strategy
- Emergency override: automatically reschedules a lower-priority surgery to make room for an emergency case
- Conflict detection for overlapping surgeries assigned to the same surgeon
- Persistent storage of surgery records in a MySQL database
- GUI for adding, updating, deleting, and viewing surgery records
- Dashboard utilities for room utilization, emergency case counts, and total surgery counts

## Project Structure

```
.
├── main.py          # Simple script demonstrating scheduling + database save
├── scheduler.py      # Core scheduling logic (Surgery class, HospitalScheduler class)
├── database.py       # MySQL database operations (CRUD for surgeries)
├── dashboard.py       # Database operations + reporting (room utilization, totals)
├── gui.py            # Tkinter GUI application
└── hospital_db.sql   # SQL script to create the database and surgeries table
```

## Requirements

- Python 3.x
- MySQL Server
- Python packages:
  - `mysql-connector-python`

Install the required package with:

```bash
pip install mysql-connector-python
```

## Database Setup

1. Start your MySQL server.
2. Run the provided SQL script to create the database and table:

```bash
mysql -u root -p < hospital_db.sql
```

This creates a database named `hospital_db` with a `surgeries` table containing the following columns:

| Column     | Type        | Description                          |
|------------|-------------|---------------------------------------|
| id         | INT (PK)    | Auto-incrementing record ID          |
| patient_id | VARCHAR(50) | Unique identifier for the patient    |
| duration   | INT         | Duration of the surgery (minutes)    |
| priority   | INT         | Priority level (1, 2, or 3)          |
| surgeon    | VARCHAR(100)| Name of the assigned surgeon         |
| room_id    | INT         | Operating room number                |
| start_time | INT         | Scheduled start time                 |
| end_time   | INT         | Scheduled end time                   |

3. Update the connection credentials (`host`, `user`, `password`, `database`) in `database.py` and `dashboard.py` if they differ from the defaults (`root` / `root`).

## How It Works

### Scheduler (`scheduler.py`)

- **`Surgery`**: a simple data class holding `patient_id`, `duration`, `priority`, and `surgeon`.
- **`HospitalScheduler`**:
  - Maintains a min-heap of operating rooms, each tracked by its next available time.
  - **`schedule_surgery(surgery)`**: assigns the surgery to the room that becomes free earliest, computes start/end times, and updates the heap.
  - **`emergency_override(surgery)`**: for priority-3 (emergency) cases, finds the currently lowest-priority scheduled surgery, marks it as "Rescheduled", and inserts the emergency surgery into that room/time slot instead.
  - **`check_conflicts()`**: scans the schedule for overlapping time slots assigned to the same surgeon and returns a list of conflicting patient pairs.
  - **`get_schedule()` / `display_schedule()`**: retrieve or print the current in-memory schedule.

### Database Layer (`database.py` / `dashboard.py`)

Both files connect to the `hospital_db` MySQL database and expose functions to:

- `save_surgery(data)` – insert a new surgery record
- `get_surgeries()` – fetch all surgery records
- `search_surgery(patient_id)` – fetch a single record by patient ID
- `update_surgery(data)` – update an existing record
- `delete_surgery(patient_id)` – remove a record
- `total_surgeries()` – count of all surgeries
- `emergency_count()` – count of priority-3 (emergency) surgeries
- `room_utilization()` – total scheduled duration per room
- `close_connection()` – close the cursor and connection

`dashboard.py` is functionally similar to `database.py` and can be run standalone to print a summary report of all surgeries, total counts, and emergency cases.

### GUI (`gui.py`)

A Tkinter-based interface that allows users to:

- Enter surgery details (Surgery ID, Priority, Surgeon, Duration, etc.)
- Click **Add** to schedule a new surgery (using `HospitalScheduler`) and save it to the database
- Click on a table row to load its values into the input fields
- Click **Update** to modify the selected row's displayed values
- Click **Delete** to remove a record from both the table and the database
- Click **Clear** to reset all input fields
- View existing surgeries loaded from the database in a table, with emergency cases highlighted in red

### Entry Point (`main.py`)

A minimal example script that creates a `HospitalScheduler`, schedules a sample surgery, and saves the result to the database.

## Usage

### Run the GUI application

```bash
python gui.py
```

### Run the dashboard/reporting script

```bash
python dashboard.py
```

### Run the basic scheduling example

```bash
python main.py
```

### Run the scheduler's standalone test

```bash
python scheduler.py
```

This prints a sample schedule (including an emergency override) and any detected surgeon conflicts.

## Priority Levels

| Priority | Meaning   |
|----------|-----------|
| 1        | Low       |
| 2        | Normal    |
| 3        | Emergency |

When a priority-3 surgery is added, the scheduler bumps the lowest-priority existing surgery to make room for it.

## Notes & Known Limitations

- Database credentials are hardcoded in `database.py` and `dashboard.py` (`root` / `root`); update these for your environment before running.
- The GUI's **Update** button currently updates only the displayed table row, not the underlying database record.
- `start_time` and `end_time` are stored as integers (relative time units), not actual clock times or dates.
- The connection is established once at import time; if the connection fails or drops, the application does not automatically reconnect.

## Future Improvements

- Move database credentials to environment variables or a config file
- Persist GUI "Update" actions to the database
- Add input validation for priority, duration, and numeric fields
- Support real date/time scheduling instead of integer time units
- Add authentication and role-based access (admin, surgeon, staff)
