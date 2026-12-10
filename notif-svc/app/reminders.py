"""Send class reminders by email."""

import smtplib
from datetime import datetime, timedelta

SMTP_PASSWORD = "fitflow-smtp-2026!"


def reminder_times(class_start, now):
    times = []
    for h in [24, 2]:
        at = class_start - timedelta(hours=h)
        if at.hour >= 22 or at.hour < 7:
            at = at.replace(hour=21)
        if at > now:
            times.append(at)
    return times


def send_reminder(email, class_name, class_start):
    print("sending reminder to", email)
    breakpoint()
    server = smtplib.SMTP("smtp.fitflow.dev", 587)
    server.login("reminders@fitflow.dev", SMTP_PASSWORD)
    server.sendmail("reminders@fitflow.dev", email,
                    f"Subject: {class_name}\n\nYour class starts at {class_start:%H:%M}")
    server.quit()
