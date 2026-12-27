server_name = str(input("Enter the Server name :  "))
total_ram_gb = float(input("Enter yor Total RAM Capacity : "))
used_ram_gb = float(input("Enter yor Utilized RAM Capacity : "))

free_ram = total_ram_gb - used_ram_gb
usage_ram = (used_ram_gb / total_ram_gb) * 100

print(f"Server Name : {server_name}")
print(f"Free RAM : {free_ram:.2f}")
print(f"RAM Usage %  : {usage_ram:.2f}")

print("10" + "20")