from scheduler import Surgery
from scheduler import HospitalScheduler

from database import save_surgery

scheduler = HospitalScheduler(3)

s1 = Surgery("P101",120,2,"Dr.Rao")

room,start,end = scheduler.schedule_surgery(s1)

save_surgery(
(
    s1.patient_id,
    s1.duration,
    s1.priority,
    s1.surgeon,
    room,
    start,
    end
)
)

print("Saved to database")