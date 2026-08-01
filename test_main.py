
import pytest
from main import WhiteNoise, logic_power_on, logic_power_off
# - `setUp`: Set up a new WhiteNoiseMachine for each test.
# - Methods:
#     - `test_initial_state`: Test if Initial state starts out correctly
#    - `test_changing_power`: Test if you can change the power from off to on, and on to off.
#     - `test_changing_sound`: Test if you can change the sound. Make sure it loops.
#     - `test_increase_volume`: Test if you can increase the volume.
#     - `test_increase_volume_max`: Test to make sure the volume cannot go over 100.
#     - `test_decrease_volume`: Test if you can decrease the volume.
#     - `test_decrease_volume_max`: Test to make sure the volume cannot go under 0.
#     - `test_reset`: Test if you can reset your white noise machine.
#     - `test_successful_valid_command`: Test if you can do specific actions based on if the power is on or off. You must test both.
#     - `test_unsuccessful_valid_command`: Test if you get an error message if you input the wrong action based on if the power is on or off. You must test both.
# - Functions:
#     - `test_successful_logic_when_power_on`: Test if the logic does exactly what its suppose to do.
#     - `test_unsuccessful_logic_when_power_on`: Test if the function returns the correct message for invalid input.
#     - `test_successful_logic_when_power_off`: Test if the logic does exactly what its suppose to do.
#     - `test_unsuccessful_logic_when_power_off`: Test if the function returns the correct message for invalid input.



@pytest.fixture
def noise():
    return WhiteNoise()


# METHOD TESTS

def test_initial_state(noise):
    assert noise.power == "Off"
    assert noise.volume == 0
    assert noise.sound == "Bright White"


def test_changing_power(noise):
    noise.change_power()
    assert noise.power == "On"
    noise.change_power()
    assert noise.power == "Off"


def test_changing_sound(noise):
    noise.change_sound()
    assert noise.sound == "Deep White"
    noise.change_sound()
    assert noise.sound == "Ocean Surf"
    noise.change_sound()
    assert noise.sound == "Bright White"


def test_increase_volume(noise):
    noise.increase_volume()
    assert noise.volume == 10
    noise.increase_volume()
    assert noise.volume == 20


def test_increase_volume_max(noise):
    noise.volume = 90
    noise.increase_volume()
    assert noise.volume == 100
    noise.increase_volume()
    assert noise.volume == 100


def test_decrease_volume(noise):
    noise.volume = 30
    noise.decrease_volume()
    assert noise.volume == 20


def test_decrease_volume_max(noise):
    noise.decrease_volume()
    assert noise.volume == 0


def test_reset(noise):
    noise.power = "On"
    noise.volume = 50
    noise.sound = "Ocean Surf"
    noise.reset()
    assert noise.power == "Off"
    assert noise.volume == 0
    assert noise.sound == "Bright White"


def test_successful_valid_command(noise):
    noise.power = "Off"
    assert noise.is_valid_command("P") is True
    assert noise.is_valid_command("QUIT") is True

    noise.power = "On"
    assert noise.is_valid_command("P S") is True
    assert noise.is_valid_command("P") is True
    assert noise.is_valid_command("V+") is True
    assert noise.is_valid_command("V-") is True
    assert noise.is_valid_command("S") is True
    assert noise.is_valid_command("QUIT") is True


def test_unsuccessful_valid_command(noise):
    noise.power = "Off"
    assert noise.is_valid_command("V+") is False
    assert noise.is_valid_command("S") is False
    assert noise.is_valid_command("INVALID_CMD") is False

    noise.power = "On"
    assert noise.is_valid_command("HELLO") is False
    assert noise.is_valid_command("123") is False


# FUNCTION TESTS

def test_successful_logic_when_power_on(noise):
    noise.power = "On"
    
    assert logic_power_on("S", noise) is None
    assert noise.sound == "Deep White"

    assert logic_power_on("V+", noise) is None
    assert noise.volume == 10

    assert logic_power_on("P", noise) is None
    assert noise.power == "Off"

    noise.power = "On"
    assert logic_power_on("P S", noise) is None
    assert noise.power == "Off"

    noise.power = "On"
    assert logic_power_on("QUIT", noise) == "quit"


def test_unsuccessful_logic_when_power_on(noise):
    noise.power = "On"
    assert logic_power_on("INVALID_INPUT", noise) == "Invalid Input."


def test_successful_logic_when_power_off(noise):
    noise.power = "Off"
    
    assert logic_power_off("P", noise) is None
    assert noise.power == "On"

    noise.power = "Off"
    assert logic_power_off("QUIT", noise) == "quit"


def test_unsuccessful_logic_when_power_off(noise):
    noise.power = "Off"
    assert logic_power_off("V+", noise) == "Invalid Input."
