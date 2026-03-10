from app.machine_logic import print_machine_data, battery_drain
import random as r
from collections import deque

test_machine_data = {"Machine ID": "Test",
                "Power": "ON",
                "Battery": 0.5,
                "Status": deque(["Test"]),
                "Warning Count": 123
                }

def test_print_machine_data(capsys):
    print_machine_data(test_machine_data)

    printed_data = capsys.readouterr()
    expected_print_output = (
                            "Machine_Test\n"
                             "Power = ON\n"
                             "Status Log: ['Test']\n"
                             "Battery = 50.0%\n"
                             )
    
    assert printed_data.out == expected_print_output

def test_battery_drain_ON():
    battery_drain(test_machine_data)

    assert test_machine_data["Battery"] == 0.45

def test_battery_drain_OFF():
    test_machine_data_2= {"Machine ID": "Test",
                "Power": "OFF",
                "Battery": 0.005,
                "Status": deque(["Test"]),
                "Warning Count": 123
                }
    
    battery_drain(test_machine_data_2)

    assert "drained to less than 1%." in test_machine_data_2["Status"][-1]