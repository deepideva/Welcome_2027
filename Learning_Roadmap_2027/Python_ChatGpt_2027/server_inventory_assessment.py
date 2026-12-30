server_name = "webapp"
server_count = 50
cpu_usage = 75.0
CPU_THRESHOLD = 90.0
cpu1_cost = int("2000")
cpu2_cost = int("2000")

backup_count = server_count

print("Server Count Details")
print("The Server count is :",server_count)
print("DataType of Server count is :",type(server_count))
print("ObjectID of Server count is :",id(server_count))

print("Backup Count Details")
print("The backup count is :",backup_count)
print("DataType of backup count is :",type(backup_count))
print("ObjectID of backup count is :",id(backup_count))

print()
print("Is Server IS Backup Count", server_count is backup_count)
print("Is Server == Backup Count", server_count == backup_count)

print("Change the server count to 100")
print()

server_count = 100

print("Server Count Details - After Server_count value changed")
print("The Server count is :",server_count)
print("DataType of Server count is :",type(server_count))
print("ObjectID of Server count is :",id(server_count))

print("Backup Count Details -  After Server_count value changed")
print("The backup count is :",backup_count)
print("DataType of backup count is :",type(backup_count))
print("ObjectID of backup count is :",id(backup_count))

print("Is Server IS Backup Count", server_count is backup_count)
print("Is Server == Backup Count", server_count == backup_count)

print("ID of cpu1-cost", id(cpu1_cost))
print("ID of cpu2-cost", id(cpu2_cost))
print("Is BOTH CPUs Same",cpu1_cost is cpu2_cost) # False: Both variables refer to different objects.
print("Is CPU1 ==  CPU2",cpu1_cost == cpu2_cost) # True: Both objects have the same value.