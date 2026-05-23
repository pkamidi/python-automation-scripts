log_file = "application.log"

try:
    with open(log_file, "r") as file:
        for line in file:
            if "ERROR" in line:
                print(line)

except FileNotFoundError:
    print("Log file not found")
