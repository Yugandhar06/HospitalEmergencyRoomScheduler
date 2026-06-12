from heapq import heappush, heappop


# -----------------------------
# Surgery Class
# -----------------------------
class Surgery:

    def __init__(
        self,
        patient_id,
        duration,
        priority,
        surgeon
    ):

        self.patient_id = patient_id
        self.duration = duration
        self.priority = priority
        self.surgeon = surgeon


# -----------------------------
# Hospital Scheduler
# -----------------------------
class HospitalScheduler:

    def __init__(self, rooms):

        self.rooms = []

        for i in range(rooms):

            heappush(
                self.rooms,
                (0, i + 1)
            )

        self.schedule = []

    # -------------------------
    # Schedule Surgery
    # -------------------------
    def schedule_surgery(
        self,
        surgery
    ):

        available_time, room_id = heappop(
            self.rooms
        )

        start = available_time

        end = (
            start +
            surgery.duration
        )

        self.schedule.append({

            "patient":
            surgery.patient_id,

            "room":
            room_id,

            "start":
            start,

            "end":
            end,

            "priority":
            surgery.priority,

            "surgeon":
            surgery.surgeon,

            "status":
            "Scheduled"

        })

        heappush(
            self.rooms,
            (end, room_id)
        )

        return (
            room_id,
            start,
            end
        )

    # -------------------------
    # Emergency Override
    # -------------------------
    def emergency_override(
        self,
        emergency_surgery
    ):

        if not self.schedule:

            return self.schedule_surgery(
                emergency_surgery
            )

        lowest_priority = min(
            self.schedule,
            key=lambda x:
            x["priority"]
        )

        lowest_priority[
            "status"
        ] = "Rescheduled"

        self.schedule.append({

            "patient":
            emergency_surgery.patient_id,

            "room":
            lowest_priority["room"],

            "start":
            lowest_priority["start"],

            "end":
            (
                lowest_priority["start"]
                +
                emergency_surgery.duration
            ),

            "priority":
            emergency_surgery.priority,

            "surgeon":
            emergency_surgery.surgeon,

            "status":
            "Emergency"

        })

        return (
            lowest_priority["room"],
            lowest_priority["start"],
            lowest_priority["start"]
            +
            emergency_surgery.duration
        )

    # -------------------------
    # Conflict Detection
    # -------------------------
    def check_conflicts(self):

        conflicts = []

        for i in range(
            len(self.schedule)
        ):

            for j in range(
                i + 1,
                len(self.schedule)
            ):

                s1 = self.schedule[i]
                s2 = self.schedule[j]

                if (
                    s1["surgeon"]
                    ==
                    s2["surgeon"]
                ):

                    overlap = not (

                        s1["end"]
                        <=
                        s2["start"]

                        or

                        s2["end"]
                        <=
                        s1["start"]

                    )

                    if overlap:

                        conflicts.append(

                            (
                                s1["patient"],
                                s2["patient"]
                            )

                        )

        return conflicts

    # -------------------------
    # Get Schedule
    # -------------------------
    def get_schedule(self):

        return self.schedule

    # -------------------------
    # Display Schedule
    # -------------------------
    def display_schedule(self):

        print("\nFINAL SCHEDULE")

        print("-" * 80)

        print(
            f"{'Patient':<10}"
            f"{'Room':<10}"
            f"{'Start':<10}"
            f"{'End':<10}"
            f"{'Priority':<10}"
            f"{'Surgeon':<15}"
            f"{'Status':<15}"
        )

        print("-" * 80)

        for s in self.schedule:

            print(

                f"{s['patient']:<10}"
                f"{s['room']:<10}"
                f"{s['start']:<10}"
                f"{s['end']:<10}"
                f"{s['priority']:<10}"
                f"{s['surgeon']:<15}"
                f"{s['status']:<15}"

            )


# -----------------------------
# Testing
# -----------------------------
if __name__ == "__main__":

    scheduler = HospitalScheduler(3)

    s1 = Surgery(
        "P101",
        120,
        2,
        "Dr Rao"
    )

    s2 = Surgery(
        "P102",
        60,
        1,
        "Dr Smith"
    )

    scheduler.schedule_surgery(s1)
    scheduler.schedule_surgery(s2)

    emergency = Surgery(
        "EMG001",
        60,
        3,
        "Dr Emergency"
    )

    scheduler.emergency_override(
        emergency
    )

    scheduler.display_schedule()

    print(
        "\nConflicts:",
        scheduler.check_conflicts()
    )