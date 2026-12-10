"""When to send class reminders."""

from datetime import datetime, timedelta

# Reminders before the class starts, longest first.
REMINDER_OFFSETS = (timedelta(hours=24), timedelta(hours=2))
QUIET_START = 22  # no reminders from 22:00
QUIET_END = 7     # ... until 07:00


def in_quiet_hours(moment: datetime) -> bool:
    return moment.hour >= QUIET_START or moment.hour < QUIET_END


def reminder_times(class_start: datetime, now: datetime) -> list[datetime]:
    """Reminder times still in the future; a reminder in quiet hours moves to 21:00 the evening before."""
    times = []
    for offset in REMINDER_OFFSETS:
        at = class_start - offset
        if in_quiet_hours(at):
            day = at if at.hour >= QUIET_START else at - timedelta(days=1)
            at = day.replace(hour=QUIET_START - 1, minute=0, second=0, microsecond=0)
        if now < at < class_start:
            times.append(at)
    return sorted(set(times))
