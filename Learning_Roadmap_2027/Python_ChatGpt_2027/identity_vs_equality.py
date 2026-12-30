server_count = int("1000")
backup_count = int("1000")
mirror_count = server_count

print("Server Count is :", server_count)
print("Backup Count is :", backup_count)
print("Mirror Count is :", mirror_count)
print()

print("Server Count ID is :", id(server_count))
print("Backup Count ID is :", id(backup_count))
print("Mirror Count ID is :", id(mirror_count))
print()

print("Is Server == Backup", server_count == backup_count) #Answer will be Yes
print("Is Server IS Backup", server_count is backup_count) #Answer will be No
print()

print("Is Server == Mirror", server_count == mirror_count) #Answer will be Yes
print("Is Server IS Mirror", server_count is mirror_count) #Answer will be Yes
