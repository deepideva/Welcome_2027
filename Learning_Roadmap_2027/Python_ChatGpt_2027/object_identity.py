server_count = 10
backup_count = server_count

print("Welcome to Python 2027")
print("Value of server_count:", server_count)
print("Value of backup_count:", backup_count)

print("Server Count ID:", id(server_count))
print("Backup Count ID:", id(backup_count))

print("Same Object:", server_count is backup_count)