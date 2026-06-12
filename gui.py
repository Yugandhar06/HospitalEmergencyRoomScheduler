from tkinter import *
from tkinter import ttk

from scheduler import Surgery, HospitalScheduler

from database import (
    save_surgery,
    get_surgeries,
    delete_surgery as db_delete_surgery
)

# -----------------------------
# Scheduler
# -----------------------------
scheduler = HospitalScheduler(3)

# -----------------------------
# Window
# -----------------------------
root = Tk()

root.title(
    "Hospital Operating Room Scheduler"
)

root.geometry("1400x700")

# -----------------------------
# Functions
# -----------------------------

def add_surgery():

    try:

        pid = surgery_id.get()
        dur = int(duration.get())
        pri = int(priority.get())
        surg = surgeon.get()

        surgery = Surgery(
            pid,
            dur,
            pri,
            surg
        )

        if pri == 3:

            room, start, end = (
                scheduler.emergency_override(
                    surgery
                )
            )

            emergency_flag = "Yes"
            status_text = "Emergency"

        else:

            room, start, end = (
                scheduler.schedule_surgery(
                    surgery
                )
            )

            emergency_flag = "No"
            status_text = "Scheduled"

        # Save in MySQL
        save_surgery(
            (
                pid,
                dur,
                pri,
                surg,
                room,
                start,
                end
            )
        )

        tag = "emergency" if pri == 3 else ""

        table.insert(
            "",
            "end",
            values=(
                f"OR-{room}",
                pid,
                pri,
                surg,
                dur,
                start,
                end,
                equipment.get(),
                emergency_flag,
                status_text
            ),
            tags=(tag,)
        )

        clear_fields()

    except Exception as e:

        print("Error:", e)


def select_record(event):

    selected = table.focus()

    values = table.item(
        selected,
        "values"
    )

    if not values:
        return

    clear_fields()

    room_id.insert(0, values[0])
    surgery_id.insert(0, values[1])
    priority.insert(0, values[2])
    surgeon.insert(0, values[3])
    duration.insert(0, values[4])
    start_time.insert(0, values[5])
    end_time.insert(0, values[6])
    equipment.insert(0, values[7])
    emergency.insert(0, values[8])
    status.insert(0, values[9])


def update_surgery():

    selected = table.focus()

    if not selected:
        return

    table.item(
        selected,
        values=(
            room_id.get(),
            surgery_id.get(),
            priority.get(),
            surgeon.get(),
            duration.get(),
            start_time.get(),
            end_time.get(),
            equipment.get(),
            emergency.get(),
            status.get()
        )
    )


def delete_surgery():

    selected = table.selection()

    if not selected:
        return

    values = table.item(
        selected[0],
        "values"
    )

    patient_id = values[1]

    db_delete_surgery(
        patient_id
    )

    table.delete(
        selected[0]
    )

    clear_fields()


def clear_fields():

    room_id.delete(0, END)
    surgery_id.delete(0, END)
    priority.delete(0, END)
    surgeon.delete(0, END)
    duration.delete(0, END)
    start_time.delete(0, END)
    end_time.delete(0, END)
    equipment.delete(0, END)
    emergency.delete(0, END)
    status.delete(0, END)

# -----------------------------
# Heading
# -----------------------------

Label(
    root,
    text="HOSPITAL OPERATING ROOM SCHEDULER",
    font=("Arial", 16, "bold")
).grid(
    row=0,
    column=0,
    columnspan=4,
    pady=20
)

# -----------------------------
# Input Fields
# -----------------------------

labels = [

    "Room ID",
    "Surgery ID",
    "Priority (1/2/3)",
    "Surgeon",
    "Duration",
    "Start Time",
    "End Time",
    "Equipment",
    "Emergency",
    "Status"

]

entries = []

for i, text in enumerate(labels):

    Label(
        root,
        text=text
    ).grid(
        row=i + 1,
        column=0,
        padx=10,
        pady=5,
        sticky="w"
    )

    e = Entry(
        root,
        width=30
    )

    e.grid(
        row=i + 1,
        column=1,
        padx=10,
        pady=5
    )

    entries.append(e)

(
    room_id,
    surgery_id,
    priority,
    surgeon,
    duration,
    start_time,
    end_time,
    equipment,
    emergency,
    status
) = entries

# -----------------------------
# Buttons
# -----------------------------

Button(
    root,
    text="Add",
    width=15,
    command=add_surgery
).grid(row=12, column=0)

Button(
    root,
    text="Update",
    width=15,
    command=update_surgery
).grid(row=12, column=1)

Button(
    root,
    text="Delete",
    width=15,
    command=delete_surgery
).grid(row=12, column=2)

Button(
    root,
    text="Clear",
    width=15,
    command=clear_fields
).grid(row=12, column=3)

# -----------------------------
# Table Frame
# -----------------------------

frame = Frame(root)

frame.grid(
    row=13,
    column=0,
    columnspan=10,
    pady=20
)

# -----------------------------
# Table
# -----------------------------

table = ttk.Treeview(frame)

table["columns"] = (

    "Room ID",
    "Surgery ID",
    "Priority",
    "Surgeon",
    "Duration",
    "Start Time",
    "End Time",
    "Equipment",
    "Emergency",
    "Status"

)

table.column("#0", width=0, stretch=NO)

for col in table["columns"]:

    table.heading(
        col,
        text=col
    )

    table.column(
        col,
        width=120,
        anchor=CENTER
    )

table.tag_configure(
    "emergency",
    foreground="red"
)

table.pack()

table.bind(
    "<ButtonRelease-1>",
    select_record
)

# -----------------------------
# Load Existing Records
# -----------------------------

rows = get_surgeries()

for row in rows:

    table.insert(
        "",
        "end",
        values=(
            f"OR-{row[5]}",
            row[1],
            row[3],
            row[4],
            row[2],
            row[6],
            row[7],
            "",
            "Yes" if row[3] == 3 else "No",
            "Scheduled"
        )
    )

# -----------------------------
# Run
# -----------------------------

root.mainloop()