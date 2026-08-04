from datetime import datetime, timedelta

def get_time(prompt):

    while True:

        user_input = input(prompt).strip()

        parts = user_input.split(":")

        if len(parts) > 3:
            print("Invalid Time Format!!")
            continue

        try:

            parts = [int(x) for x in parts]

            # Fill missing minute/second with 00
            while len(parts) < 3:
                parts.append(0)

            hour, minute, second = parts

            if not (0 <= hour <= 23):
                raise ValueError

            if not (0 <= minute <= 59):
                raise ValueError

            if not (0 <= second <= 59):
                raise ValueError

            return datetime(1900, 1, 1, hour, minute, second)

        except ValueError:
            print("Invalid Input. Use 24 hours format (hh:mm:ss)")

print("\n========== OFFICE HOURS CALCULATOR ==========\n")

# Office In Time
office_in = get_time("Office In Time   : ")

# Store all break durations
breaks = []

# Keeps track of the latest valid time
last_time = office_in

while True:

    # ---------------- Break Start ---------------- #

    while True:

        break_start = get_time("Break Start Time : ")

        if break_start <= last_time:
            print("Break Start must be after the previous break/end time.\n")
        else:
            break

    # ---------------- Break End ---------------- #

    while True:

        break_end = get_time("Break End Time   : ")

        if break_end <= break_start:
            print("Break End must be after Break Start.\n")
        else:
            break

    # Save break duration
    breaks.append(break_end - break_start)

    # Update last valid time
    last_time = break_end

    # Ask for another break
    while True:

        another = input("\nDid you take another break? (Y/N): ").strip().upper()

        if another in ("Y", "N"):
            break

        print("Please enter Y or N.")

    if another == "N":
        break

# ---------------- Calculations ---------------- #

total_break_duration = sum(breaks, timedelta())

office_duration = timedelta(hours=8, minutes=30)
allowed_break = timedelta(hours=1, minutes=30)

extra_break = max(total_break_duration - allowed_break, timedelta())

required_out = office_in + office_duration + extra_break

# ---------------- Display ---------------- #

total_seconds = int(total_break_duration.total_seconds())

hours = total_seconds // 3600
minutes = (total_seconds % 3600) // 60
seconds = total_seconds % 60

print("\n========== RESULT ==========\n")

print("Office In Time :", office_in.strftime("%I:%M:%S %p"))
print(f"Total Break    : {hours:02}:{minutes:02}:{seconds:02}")
print("Required Out   :", required_out.strftime("%I:%M:%S %p"))

print("\nBreak Summary")
print("-------------")

for i, duration in enumerate(breaks, start=1):

    total = int(duration.total_seconds())

    h = total // 3600
    m = (total % 3600) // 60
    s = total % 60

    print(f"Break {i:<2}: {h:02}:{m:02}:{s:02}")

print("\n============================")