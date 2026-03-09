# Physical states of electric machine
# POWER SWITCH: ON / OFF.
# BATTERY LEVEL: Random generated.

# SENSOR VARIABLES
# POWER SWITCH: 11 - 13V is normal range.
# CURRENT DRAW = 0 A at idle, current draw > 0 and < 100 A during operation is normal.

# Initialise machine physical states and sensor values.
# Simulate telemetric devices by pulling data from machine every 5s.
# Based on sensor values, generate status in log history and act accordingly.

import random as r
import time
from collections import deque

def generate_machine_states(machine_id):

    power_state = ["ON", "OFF"]
    status_log = deque(["Normal"], maxlen=10)

    machine_data = {"Machine ID": machine_id,
                "Power": r.choice(power_state),
                "Battery": r.random(),
                "Status": status_log, # assume machine always initialise with Normal
                "Warning Count": 0
                }

    power_switch_voltage = 0
    battery_output_current = 0

    # Generate random sensor values
    if machine_data["Power"] == "OFF":
        power_switch_voltage = 0
        battery_output_current = 0

    else:
        power_switch_voltage = round(r.uniform(9, 15), 2)
        battery_output_current = round(r.uniform(0, 150), 2)


    # Assign generated values to dict
    machine_data["Power Switch Voltage"] = power_switch_voltage
    machine_data["Current Draw"] = battery_output_current

    return machine_data

def print_machine_data(machine_data):
    print("Machine_" + machine_data["Machine ID"])
    print("Power state is " + machine_data["Power"])
    print("Status Log:" + str(list(machine_data["Status"])))
    print("Battery level is " + str(round(machine_data["Battery"]*100, 1)) + "%")

def check_machine_data(machine_data):    
    # Check if machine is ON/OFF. If OFF, no updates to status_level.
    if machine_data["Power"] == "OFF":
        print_machine_data(machine_data)
        print("Machine is OFF.")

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
    if machine_data["Battery"] > 0.05 and machine_data["Power"] == "ON":
        machine_data["Battery"] -= 0.05

    elif machine_data["Battery"] <= 0.05 and machine_data["Power"] == "ON":
        cut_off_power(machine_data)
        machine_data["Status"] = "Shutdown due to Low Battery"

    elif machine_data["Battery"] < 0.01:
        machine_data["Status"] = "Battery is drained to 0."

    else:
        machine_data["Battery"] -= 0.01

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


machine_id_list = ["A",
                   "B", 
                   "C"]
machine_fleet = []

try: 
    if __name__ == "__main__":
        for i in machine_id_list:
            machine_fleet.append(generate_machine_states(i))

        for row in machine_fleet:
            print_machine_data(row)
            print("---")

        print("====Initialised Machines Data====")    
        time.sleep(10)

        while True:
            for row in machine_fleet:
                check_machine_data(row)
                check_over_current(row)
                check_warning_count(row)
                battery_drain(row)
                print("------")

            print("========================")
            time.sleep(5)

except KeyboardInterrupt:
    print("\nSimulation stopped by user.")
    print("Shutting down simulation.")
    for row in machine_fleet:
        cut_off_power(row)