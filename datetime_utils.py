"""
datetime_utils.py
-----------------
Provides current date and time reporting using Python's built-in datetime module.
Covers FR-03 (current date) and FR-04 (current time).
"""

from datetime import datetime


def get_current_time() -> str:
    """Return the current system time formatted as HH:MM AM/PM."""
    now = datetime.now()
    return f"It's currently {now.strftime('%I:%M %p').lstrip('0')}."


def get_current_date() -> str:
    """Return the current system date formatted cleanly."""
    now = datetime.now()
    return f"Today's date is {now.strftime('%A, %B %d, %Y')}."
