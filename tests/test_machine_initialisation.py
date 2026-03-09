# Arrange
from app.machine_initialisation import generate_machine_states

# Act
def test_generated_data():
    test_machine_id = "A"
    machine_data = generate_machine_states(test_machine_id)

    # Assert
    assert "Machine ID" in machine_data # Ensure keys are present in dict
    assert "Power" in machine_data
    assert machine_data["Battery"] >= 0 and machine_data["Battery"] <= 1 # ensure values make sense
    assert machine_data["Status"][0] == "Normal"
    assert machine_data["Warning Count"] == 0
    assert "Power Switch Voltage" in machine_data
    assert "Current Draw" in machine_data