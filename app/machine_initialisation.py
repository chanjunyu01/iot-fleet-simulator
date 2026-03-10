import random as r
# from collections import deque

def generate_machine_states(machine_id):

    power_state = ["ON", "OFF"]
    # status_log = deque(["Normal"], maxlen=10)
    status_log = ["Normal"]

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