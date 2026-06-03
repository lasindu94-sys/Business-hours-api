from typing import Tuple


def time_to_minutes(t: str) -> int:
    """Convert HH:MM string to total minutes since midnight."""
    h, m = map(int, t.split(":"))
    return h * 60 + m


def get_current_status(day_schedule: dict, time_str: str) -> Tuple[bool, str]:
    """
    Given a day schedule and a time string (HH:MM), determine if the business is open.
    Returns (is_open: bool, message: str)
    """
    if day_schedule.get("closed", False):
        return False, "Closed today — this business type does not operate on this day."

    open_time = day_schedule.get("open")
    close_time = day_schedule.get("close")

    if not open_time or not close_time:
        return False, "No hours data available for this day."

    try:
        check_minutes = time_to_minutes(time_str)
    except ValueError:
        return False, f"Invalid time format '{time_str}'. Please use HH:MM in 24hr format."

    open_minutes = time_to_minutes(open_time)
    # Handle overnight closing (e.g. bar closes at 02:00)
    close_minutes = time_to_minutes(close_time)
    if close_minutes == 0:
        close_minutes = 24 * 60  # treat 00:00 as midnight end of day

    if open_minutes <= check_minutes < close_minutes:
        mins_until_close = close_minutes - check_minutes
        hours_left = mins_until_close // 60
        mins_left = mins_until_close % 60
        if hours_left > 0:
            time_left = f"{hours_left}h {mins_left}m"
        else:
            time_left = f"{mins_left}m"
        return True, f"Open. Closes at {close_time} ({time_left} remaining)."
    elif check_minutes < open_minutes:
        mins_until_open = open_minutes - check_minutes
        hours_until = mins_until_open // 60
        mins_until = mins_until_open % 60
        if hours_until > 0:
            time_until = f"{hours_until}h {mins_until}m"
        else:
            time_until = f"{mins_until}m"
        return False, f"Not open yet. Opens at {open_time} (in {time_until})."
    else:
        return False, f"Closed. Was open until {close_time} today."
