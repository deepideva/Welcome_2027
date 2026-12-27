hostname = "prod-web-01"
cpu_cores= 4
disk_used_percent = 78.5
is_server_up = True

print(f"Server Name: {hostname}")
print(f"CPU Cores: {cpu_cores}")
print(f"Disk Usage: {disk_used_percent}%")
print(f"Status (Up?): {is_server_up}")

print(type(disk_used_percent), " Datatype")