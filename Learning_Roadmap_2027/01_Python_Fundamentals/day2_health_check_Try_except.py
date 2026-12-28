cpu_input = input("Enter CPU usage percentage: ").strip()
ram_input = input("Enter RAM usage percentage: ").strip()

try:
    cpu = float(cpu_input)
    ram = float(ram_input)

    if cpu >= 85 and ram >= 85:
        print("CRITICAL: Both CPU and RAM overloaded!")
    elif cpu >= 85 or ram >= 85:
        print("WARNING: High resource usage detected!")
    else:
        print("OK: Server is healthy.")

except ValueError:
    print("Invalid input. Please enter numeric values for CPU and RAM usage.")
