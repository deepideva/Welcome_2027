total_disk = float(input("Total Available Disk (GB)"))
used_disk = float(input("Total Utilized Disk (GB)"))

free_disk = total_disk - used_disk
usage_percent = (used_disk/total_disk)*100

print(f"Free Space : {free_disk} GB")
print(f"Usage: {usage_percent:.2f}%")