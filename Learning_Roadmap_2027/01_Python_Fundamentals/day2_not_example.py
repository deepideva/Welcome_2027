server_name = input("Enter server name: ").strip()
status = input("Enter server status (Yes/No): ").strip().lower()

if status not in ("yes", "no"):
    print("Invalid input for server status. Please enter 'Yes' or 'No'.")
else:
    is_server_up = status == "yes"

    if not is_server_up:
        print(f"Server {server_name} is down. Please check the server.")
    else:
        print(f"OK: Server {server_name} is UP and running.")