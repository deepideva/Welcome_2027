server_name=input("Server name please : ")
disk_usage = float(input("Enter Disk Used %"))
is_prod=input("Is this Prod Server ? (Yes / No ) ").lower()

if disk_usage >= 90 and is_prod =="yes":
    print(f"CRITICAL ALERT on {server_name} Prod disk {disk_usage} % full! Immediate attention needed")
elif disk_usage >= 80:
    print(f"Warning on {server_name} Prod disk {disk_usage} % is High!")
elif disk_usage >= 0 and disk_usage <80:
    print(f"OK: {server_name} Prod disk {disk_usage} Usage % is Healthy!")
else:
    print("Invalid Number")
