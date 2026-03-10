import streamlit as st
import pandas as pd
import time
# from app.main import machine_id_list
from app.machine_initialisation import generate_machine_states
from app.machine_logic import check_machine_data, check_over_current, check_warning_count, battery_drain



# Page Config
st.set_page_config(page_title="Fleet Dashboard")
st.title("IoT Fleet Simulator Dashboard")

# Setting up memory (session state)
if "telemetry" not in st.session_state:
    st.session_state["telemetry"] = []

if "initialisation" not in st.session_state:
    st.session_state["initialisation"] = []

if "backend_data" not in st.session_state:
    st.session_state["backend_data"] = []

if "initialised_time" not in st.session_state:
    st.session_state["initialised_time"] = 0  

if "machine_id_list" not in st.session_state:
    st.session_state["machine_id_list"] = [] 


# create placeholders
st.subheader("Battery Level")
battery_level_chart = st.empty()

st.subheader("Updated Fleet Data")
updated_fleet_data_table = st.empty()


# Initialisation
if not st.session_state["backend_data"]:
    st.session_state["machine_id_list"] = ["A", "B", "C"]

    st.session_state["initialised_time"] = pd.Timestamp.now()
    for id in st.session_state["machine_id_list"]:
        machine_data = generate_machine_states(id)
        machine_data["Current Timestamp"] = st.session_state["initialised_time"]
        machine_data["Elapsed Time"] = 0
        # st.session_state["telemetry"].append(machine_data)
        st.session_state["initialisation"].append(machine_data)
        st.session_state["backend_data"].append(machine_data)

# Convert list into DataFrame & reformat battery display
df = pd.DataFrame(st.session_state["initialisation"])
formatted_df = df.style.format({
            "Battery": "{:.1%}",
            "Power Switch Voltage": "{:.1f} V",
            "Current Draw": "{:.1f} A"
        })

# Create sub-section & Plot Table for initial fleet data
st.subheader("Initial Fleet Data")
initial_fleet_data_table = st.empty()
st.table(formatted_df)

# Create while loop for starting dashboard
while True:
    current_time = pd.Timestamp.now()
    time_elapsed = (current_time - st.session_state["initialised_time"]).seconds
    for machine in st.session_state["backend_data"]:
        machine["Elapsed Time"] = time_elapsed
        check_machine_data(machine)
        check_over_current(machine)
        check_warning_count(machine)
        battery_drain(machine)

        snapshot = {"Elapsed Time": machine["Elapsed Time"],
                "Machine ID": machine["Machine ID"],
                "Power": machine["Power"],
                "Battery": machine["Battery"],
                "Status": machine["Status"][-1],
                "Warning Count": machine["Warning Count"],
                "Power Switch Voltage": machine["Power Switch Voltage"],
                "Current Draw": machine["Current Draw"]
                }


        st.session_state["telemetry"].append(snapshot)

    # limit max data stored
    if len(st.session_state["telemetry"]) > 150:
        st.session_state["telemetry"] = st.session_state["telemetry"][-150:]

    # convert list of dictionary into DataFrame for easy plotting
    df = pd.DataFrame(st.session_state["telemetry"])

    # data prep for plotting chart
    chart_data = df.pivot(index="Elapsed Time", columns="Machine ID", values="Battery")

    # Plot chart for battery level
    with battery_level_chart.container():
        st.line_chart(chart_data)

    # Plot Table for Updated Fleet data
    with updated_fleet_data_table.container():
        latest_df = df.tail(len(st.session_state["machine_id_list"]))
        formatted_df = latest_df.style.format({
            "Battery": "{:.1%}",
            "Power Switch Voltage": "{:.1f} V",
            "Current Draw": "{:.1f} A"
        })
        st.table(formatted_df)
    
    # time delay
    time.sleep(5)