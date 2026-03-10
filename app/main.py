import time
from machine_logic import *
from machine_initialisation import *
import os

machine_id_list = []

# extract inputted machine id list
raw_machine_id_list = os.getenv("MACHINE_IDS", "UNKNOWN_ID")

# split input id list by comma
temp_list = raw_machine_id_list.split(",")

# for each id, clean by removing white spaces
for i in temp_list:
    cleaned_id = i.strip()
    machine_id_list.append(cleaned_id)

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