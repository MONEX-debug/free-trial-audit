#!/usr/bin/env python3
"""Compute free-trial conversion, cancel-by, and reminder dates.

Usage:
    python3 trial_dates.py --start 2026-12-24 --days 14
    python3 trial_dates.py --start 2026-12-24 --days 7 --buffer 2 --remind 3

Stdlib only. Prints ISO dates; makes no network calls and stores nothing.
The cancel-by date is the conversion date minus the buffer (default 1 day),
so cancelling on or before it avoids the first charge under the common
"charged when the trial ends" model. Always confirm the provider's own
conversion timing in its terms — this script does date maths, not advice.
"""

import argparse
from datetime import date, timedelta


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--start", required=True, help="Trial start date, YYYY-MM-DD")
    parser.add_argument("--days", required=True, type=int, help="Trial length in days")
    parser.add_argument(
        "--buffer", type=int, default=1,
        help="Days before conversion to cancel by (default: 1)",
    )
    parser.add_argument(
        "--remind", type=int, default=2,
        help="Days before cancel-by to set a reminder (default: 2)",
    )
    args = parser.parse_args()

    if args.days <= 0:
        parser.error("--days must be positive")
    if args.buffer < 0 or args.remind < 0:
        parser.error("--buffer and --remind cannot be negative")

    start = date.fromisoformat(args.start)
    conversion = start + timedelta(days=args.days)
    cancel_by = conversion - timedelta(days=args.buffer)
    reminder = cancel_by - timedelta(days=args.remind)

    print(f"trial_start:  {start.isoformat()}")
    print(f"conversion:   {conversion.isoformat()}")
    print(f"cancel_by:    {cancel_by.isoformat()}")
    print(f"reminder:     {reminder.isoformat()}")


if __name__ == "__main__":
    main()
