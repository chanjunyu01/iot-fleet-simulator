def print_machine_data(machine_data):
    print("Machine_" + machine_data["Machine ID"])
    print("Power = " + machine_data["Power"])
    print("Status Log: " + str(list(machine_data["Status"])))
    print("Battery = " + str(round(machine_data["Battery"]*100, 1)) + "%")

def check_machine_data(machine_data):    
    # Check if machine is ON/OFF. If OFF, no updates to status_level.
    if machine_data["Power"] == "OFF":
        print_machine_data(machine_data)

    # If machine is ON, check voltage & current, and update status_level.
    else:
        print_machine_data(machine_data)
        # Logic check on generated number and output message:
        if machine_data["Power Switch Voltage"] < 11 or machine_data["Power Switch Voltage"] > 13:
            machine_data["Status"].append("Warning")
            machine_data["Warning Count"] += 1
            print("Power supply is unusual, at " + str(machine_data["Power Switch Voltage"]) + "V. Warning status count +1.")

        else:
            print("Power supply is normal, at " + str(machine_data["Power Switch Voltage"]) + "V")

        # Logic check on generated number and output message:
        if machine_data["Current Draw"] > 100:
            machine_data["Status"].append("Critical")
            print("Current output is too high, at " + str(machine_data["Current Draw"]) + "A. Setting status to Critical.")

        else:
            print("Current output is normal, at " + str(machine_data["Current Draw"]) + "A")

def cut_off_power(machine_data):
        machine_data["Power"] = "OFF"
        machine_data["Power Switch Voltage"] = 0
        machine_data["Current Draw"] = 0

def battery_drain(machine_data):
    if machine_data["Power"] == "ON":
        if machine_data["Battery"] > 0.05:
            machine_data["Battery"] -= 0.05

        elif machine_data["Battery"] <= 0.05:
            cut_off_power(machine_data)
            machine_data["Status"].append("Shutdown due to Low Battery")

    if machine_data["Power"] == "OFF":
        if machine_data["Status"][-1] != "Battery is drained to less than 1%.":
            if machine_data["Battery"] >= 0.01:
                machine_data["Battery"] -= 0.01

            else:
                machine_data["Status"].append("Battery is drained to less than 1%.")

def check_over_current(machine_data):
    #  if detected machine is over-current, cut off power:
    if machine_data["Status"][-1] == "Critical":
        cut_off_power(machine_data)
        print("Machine is in Critical status, switching off Power...")
        machine_data["Status"].append("Shutdown due to over-current")

def check_warning_count(machine_data):
    # if warning state > 3 times:
    if machine_data["Status"][-1] == "Warning" and machine_data["Warning Count"] > 3:
        cut_off_power(machine_data)
        print("Machine in Warning state for more than 3 times. Switching off Power ...")
        machine_data["Status"].append("Shutdown due to irregular voltage")