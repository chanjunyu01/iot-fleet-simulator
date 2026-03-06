# Physical states of electric machine
# POWER SWITCH: ON / OFF
# WORKING STATE: IDLE / OPERATING
# BATTERY LEVEL: 0 - 25%, 26 - 50%, 51 - 75%, 76 - 100%

# SENSOR VARIABLES
# POWER SWITCH: 11 - 13V normal range
# WORKING STATE: Current draw = 0 A at idle, current draw > 0 and < 100 A during operation
# BATTERY LEVEL: 0 - 25%, 26 - 50%, 51 - 75%, 76 - 100%

# Initialise machine physical states
# Based on physical states, generate a logical sensor value
# Based on sensor value, generate message to feedback physical state

import random as r
import time

def generate_machine_states(machine_id):

    power_state = ["ON", "OFF"]

    machine_data = {"Machine ID": machine_id,
                "Power": r.choice(power_state),
                "Battery": round(r.random(),3),
                "Status": "Normal"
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
    print("Battery level is " + str(machine_data["Battery"]*100) + "%")

def check_machine_data(machine_data):    
    # Check if machine is ON/OFF. If OFF, no updates to status_level.
    if machine_data["Power"] == "OFF":
        print(machine_data)
        print("Machine is OFF.")

    # If machine is ON, check voltage & current, and update status_level.
    else:
        print(machine_data)
        # Logic check on generated number and output message:
        if machine_data["Power Switch Voltage"] < 11 or machine_data["Power Switch Voltage"] > 13:
            print("Power supply is unusual, at " + str(machine_data["Power Switch Voltage"]) + "V")
            machine_data["Status"] = "Warning"

        else:
            print("Power supply is normal, at " + str(machine_data["Power Switch Voltage"]) + "V")

        # Logic check on generated number and output message:
        if machine_data["Current Draw"] > 100:
            print("Current output is too high, at " + str(machine_data["Current Draw"]) + "A")
            machine_data["Status"] = "Critical"

        else:
            print("Current output is normal, at " + str(machine_data["Current Draw"]) + "A")

def cut_off_power(machine_data):
    # if detected machine is over-current, cut off power:
    if machine_data["Status"] == "Critical":
        machine_data["Power"] = "OFF"
        machine_data["Power Switch Voltage"] = 0
        machine_data["Current Draw"] = 0

        print("Machine is in Critical status, switching off Power...")
        machine_data["Status"] = "Shutdown due to over-current" # feedback to user that there has been an over-current issue.

def battery_drain(machine_data):
    if machine_data["Power"] == "ON":
        machine_data["Battery"] -= 0.05

    else:
        machine_data["Battery"] -= 0.01


machine_id_list = ["A",
                   "B", 
                   "C"]
machine_fleet = []

if __name__ == "__main__":
    for i in machine_id_list:
        machine_fleet.append(generate_machine_states(i))

    for row in machine_fleet:
        print_machine_data(row)
        print("---")

    while True:
        for row in machine_fleet:
            print("Machine " + row["Machine ID"])
            check_machine_data(row)
            cut_off_power(row)
            battery_drain(row)
            print("------")

        print("========================")
        time.sleep(5)