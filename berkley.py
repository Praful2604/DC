from datetime import datetime, timedelta

def convert_to_datetime(time_str):
    return datetime.strptime(time_str, "%H:%M")

def convert_to_str(dt):
    return dt.strftime("%H:%M")

def berkeley_algorithm():
    # Initial system times
    system_1_time = convert_to_datetime("03:00")
    system_2_time = convert_to_datetime("02:50")
    system_3_time = convert_to_datetime("03:25")

    systems = [system_1_time, system_2_time, system_3_time]

    # Convert all times to minutes and calculate average
    total_minutes = sum((s.hour * 60 + s.minute) for s in systems)
    avg_minutes = total_minutes / len(systems)

    avg_hour = int(avg_minutes // 60)
    avg_minute = int(avg_minutes % 60)

    average_time = convert_to_datetime(f"{avg_hour:02}:{avg_minute:02}")

    print("Average Time (Coordinator): - berkley.py:26", convert_to_str(average_time))

    # Before Adjustment
    print("\nBefore Adjustment: - berkley.py:29")
    for i, system_time in enumerate(systems, start=1):
        print(f"System{i} time: - berkley.py:31", convert_to_str(system_time))

    # After Adjustment
    print("\nAfter Adjustment: - berkley.py:34")
    for i, system_time in enumerate(systems, start=1):
        time_difference = average_time - system_time
        adjusted_time = system_time + time_difference
        print(f"System{i} adjusted time: - berkley.py:38", convert_to_str(adjusted_time))

# Run the algorithm
berkeley_algorithm()