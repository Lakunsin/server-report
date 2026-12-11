import json
import csv


def load_servers():
    try:
        with open("servers.json", "r") as file:
            servers = json.load(file)
        return servers

    except FileNotFoundError:
        print("Error: servers.json file not found.")
        return None
    
def count_status(servers):
        running = 0
        stopped = 0
    
        for server in servers:
            if server["status"] == "running":
                running += 1
            elif server["status"] == "stopped":
                stopped += 1
        return running, stopped


def find_missing_owners(servers):
    missing_owners = []

    for server in servers:
        if "owner" not in server["tags"]:
            missing_owners.append(server["name"])

    return missing_owners


def find_high_cpu(servers):
    high_cpu = []

    for server in servers:
        if server["cpu"] >= 80:
            high_cpu.append(server)

    return high_cpu


def save_report(high_cpu):
    with open("report.csv", "w", newline="") as file:
        writer = csv.writer(file)

        writer.writerow(["name", "env", "status", "cpu"])

        for server in high_cpu:
            writer.writerow([
                server["name"],
                server["env"],
                server["status"],
                server["cpu"]
            ])

    print("Report saved to report.csv")

servers = load_servers()

if servers is not None:
    running, stopped = count_status(servers)
    missing_owners = find_missing_owners(servers)
    high_cpu = find_high_cpu(servers)
    high_cpu_names = [server["name"] for server in high_cpu]

    print(f"Servers: {len(servers)}")
    print(f"Running: {running}")
    print(f"Stopped: {stopped}")
    print(f"Missing owner tag: {", ".join(missing_owners)}")
    print(f"High CPU (80%+): {', '.join(high_cpu_names)}")

    save_report(high_cpu)