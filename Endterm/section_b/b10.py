import pendulum
from airflow.timetables.trigger import CronTriggerTimetable, DeltaTriggerTimetable
from airflow.timetables.base import TimeRestriction

start = pendulum.datetime(2026, 12, 9, 0, 0, tz="Asia/Kolkata")
end = pendulum.datetime(2026, 12, 15, 23, 59, tz="Asia/Kolkata")
restriction = TimeRestriction(earliest=start, latest=end, catchup=True)

schedules = [
    ("Schedule i) CronTriggerTimetable('30 18 * * MON-FRI', timezone='Asia/Kolkata')", 
     CronTriggerTimetable("30 18 * * MON-FRI", timezone="Asia/Kolkata")),
    ("Schedule ii) CronTriggerTimetable('0 */6 * * SAT,SUN', timezone='Asia/Kolkata')", 
     CronTriggerTimetable("0 */6 * * SAT,SUN", timezone="Asia/Kolkata")),
    ("Schedule iii) DeltaTriggerTimetable(duration(days=3))", 
     DeltaTriggerTimetable(pendulum.duration(days=3))),
]

for label, tt in schedules:
    runs = []
    last_info = None
    while True:
        info = tt.next_dagrun_info(last_automated_data_interval=last_info, restriction=restriction)
        if info is None:
            break
        runs.append(info.run_after)
        last_info = info.data_interval

    print(f"{label}: {len(runs)} runs")
    for idx, r in enumerate(runs, 1):
        print(f"[{idx}] {r} ({r.format('ddd')})")
    print()
