server_count = 10
backup_count = server_count

print("Before Re Assignment")

print("Server Count is :", server_count)
print("Backup Count is :", backup_count)

print("Server Count ID is:", id(server_count))
print("Backup Count ID is:", id(backup_count))

print("Is Both are Same Object :", server_count is backup_count)

###### Re Assignment 

server_count = 20
print("\n")

print("After Re Assignment\n")

print("Server Count is :", server_count)
print("Backup Count is :", backup_count)

print("Server Count ID is:", id(server_count))
print("Backup Count ID is:", id(backup_count))

print("Is Both are Same Object :", server_count is backup_count)