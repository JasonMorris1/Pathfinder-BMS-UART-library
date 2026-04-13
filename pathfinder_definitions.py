from dataclasses import dataclass
from typing import Optional, Sequence


@dataclass(frozen=True)
class FieldDefinition:
    name: str
    scale: float = 1.0
    offset: float = 0.0
    lookup: Optional[Sequence] = None

    def decode(self, raw_value):
        if self.lookup is not None:
            if raw_value < 0 or raw_value >= len(self.lookup):
                return None
            return self.lookup[raw_value]
        return raw_value * self.scale + self.offset


START_BYTE = b'\xFE'
STOP_BYTE = b'\xFD'

REQ_MFD_DATA = b'\x01'
REQ_ALL_SETTINGS = b'\x02'
REQ_BASIC_INFO = b'\x03'
REQ_CELL_VOLTS = b'\x04'
REQ_DEV_NAME = b'\x05'
REQ_MFG_NAME = b'\x06'
READ_MFG_NAME = b'\x16'
SET_IDLE_CURRENT = b'\x18'  # opcode only

# CALIBRATE_CURRENT_GAIN = b'0x19'
# REQUEST_CURRENT_CAL_STATE
# READ_MFG_NAME


WRITE_REGISTER = b'\x0E'
WRITE_BMS_NAME = b'\x11'

# Target Register
# 0 BALANCER_START_VOLTAGE = b'\x02'
# 1 DELTA_TO_BALANCE
# 2 MAX_CELLS_TO_BALANCE =
# 3 CHARGE_OVERTEMP_THRESHOLD
# 4 CHARGE_OVERTEMP_RECOVERY
# 5 CHARGE_OVERTEMP_DELAY
# 6 CHARGE_UNDERTEMP_THRESHOLD
# 7 CHARGE_UNDERTEMP_RECOVERY
# 8 CHARGE UNDERTEMP_DELAY


# response op codes:
# 0x20 Login required
# 0x21 Data out of range
# 0x22 String too long
# 0x23 Invalid or unknown register
# 0x24 Bad checksum
# 0x26 Bad i2c checksum
# 0x27 Wrong Password
# 0x2D Value Clamped


EOT_BYTE = b'\xfd'
SOT_BYTE = b'\xfe'

MV_LOOKUP = [10, 20, 40, 60, 80, 100, 125, 150, 175, 200, 250, 300, 350, 400, 450, 500]
INVALID_INT32 = -2147483648

fmt_0x01 = (
    "i"  # Lot_Code
    "i"  # Firmware_version_major
    "i"  # Firmware_version_minor
)

fmt_0x02 = (
    "<"
    "h2x"  # 0 Balancer Start Voltage
    "B3x"  # 1 Delta to Balance
    "B3x"  # 2 Max Cells to Balance
    "b3x"  # 3 Charge Overtemp Threshold
    "b3x"  # 4 Charge Overtemp Recovery 
    "B3x"  # 5 Charge Overtemp Delay
    "b3x"  # 6 Charge Undertemp Threshold
    "b3x"  # 7 Charge Undertemp Recovery
    "B3x"  # 8 Charge Undertemp Delay
    "b3x"  # 9 Discharge Overtemp Threshold
    "b3x"  # 10 Discharge Overtemp Recovery
    "B3x"  # 11 Discharge Overtemp Delay
    "b3x"  # 12 Discharge Undertemp Threshold
    "b3x"  # 13 Discharge Undertemp Recovery
    "B3x"  # 14 Discharge Undertemp Delay 
    "B3x"  # 15 Cell Overvoltage Threshold
    "B3x"  # 16 Cell Overvoltage Recovery Hysteresis
    "H2x"  # 17 Cell Overvoltage Delay 
    "B3x"  # 18 Cell Undervoltage Threshold 
    "B3x"  # 19 Cell Undervoltage Recovery Hysteresis
    "H2x"  # 20 Cell Undervoltage Delay 
    "i"  # 21 Charge Overcurrent Threshold
    "B3x"  # 22 Charge Overcurrent Delay
    "i"  # 23 Discharge Overcurrent Threshold 
    "B3x"  # 24 Discharge Overcurrent Delay
    "B3x"  # 25 Fault Recovery Time (shared)
    "I"  # 26 L2 Discharge Overcurrent Threshold
    "B3x"  # 27 L2 Discharge Overcurrent Delay
    "B3x"  # 28 L2 FET Overtemp Threshold
    "B3x"  # 29 L2 FET Overtemp Recovery
    "B3x"  # 30 L2 FET Overtemp Delay
    "i"  # 31 L3 Short Circuit Threshold
    "i"  # 32 L3 Short Circuit Delay 
    "B3x"  # 33 L3 Short Circuit Recovery
    "i"  # 34 PF Charge Overcurrent
    "B3x"  # 35 PF Charge Overcurrent Delay
    "i"  # 36 PF Discharge Overcurrent 
    "B3x"  # 37 PF Discharge Overcurrent Delay 0
    "h2x"  # 38 PF Cell Overvoltage Threshold 
    "B3x"  # 39 PF Cell Overvoltage Delay
    "h2x"  # 40 PF Cell Undervoltage Threshold
    "B3x"  # 41 PF Cell Undervoltage Delay 
    "I"  # 42 Design Capacity
    "?3x"  # 43 NTC1 Active
    "?3x"  # 44 NTC2 Active 
    "?3x"  # 45 NTC3 Active
    "?3x"  # 46 NTC4 Active 
    "I"  # 47 Pre-discharge Timeout 
    "B3x"  # 48 Pre-discharge Target Percent
    "I"  # 49 Pre-discharge Retry Time
)

fmt_0x03 = (
    "<"
    "h2x"  # 0 Stack Voltage (10mV) 
    "i"  # 1 Pack Current (mA) 
    "I"  # 2 Remaining Capacity (mAh)
    "I"  # 3 Reserved
    "I"  # 4 Cycle Count
    "H2x"  # 5 Cell Balancer Status (bitfield)
    "I"  # 6 Current Errors 1 (bitfield) (note 3)
    "I"  # 7 Current Errors 2 (bitfield) (note 3) 
    "i"  # 8 firmware_version_major
    "i"  # 9 firmware_version_minor
    "B3x"  # 10 State of Charge (SOC) 
    "?3x"  # 11 CHG FET status (0=off 1=on) *
    "?3x"  # 12 DSG FET status (0=off 1=on) *
    "?3x"  # 13 CHG FET command (0=off 1=on)  *
    "?3x"  # 14 CHG FET command (0=off 1=on) *
    "?3x"  # 15 DSG switch state (0=off 1=on) *
    "i"  # 16 Cell Count (3 to 16) 
    "?3x"  # 17 NTC1 active (0=disabled 1= active)
    "?3x"  # 18 NTC1 active (0=disabled 1= active) 
    "?3x"  # 19 NTC1 active (0=disabled 1= active) 
    "?3x"  # 20 NTC1 active (0=disabled 1= active)
    "i"  # 21 NTC1 temperature (.1 kelvin) 
    "i"  # 22 NTC2 temperature (.1 kelvin)
    "i"  # 23 NTC3 temperature (.1 kelvin)
    "i"  # 24 NTC4 temperature (.1 kelvin) 
    "H2x"  # 25 Active cell inputs (0=disabled 1= active)
    "i"  # 26 Session values Max Voltage
    "i"  # 27 Session values Min Voltage
    "i"  # 28 Session values Max Charge Current 
    "i"  # 29 Session values Max Discharge Current
    "i"  # 30 Session values Max Charge Power
    "i"  # 31 Session values Max Discharge Power 
    "H2x"  # 32 alarm_count_charge_undertemp
    "H2x"  # 33 alarm_count_discharge_undertemp
    "H2x"  # 34 alarm_count_internal_undertemp
    "H2x"  # 35 alarm_count_charge_overtemp
    "H2x"  # 36 alarm_count_discharge_overtemp
    "H2x"  # 37 alarm_count_internal_overtemp
    "H2x"  # 38 alarm_count_fet_overtemp
    "H2x"  # 39 alarm_count_cell_undervolt
    "H2x"  # 40 alarm_count_cell_overvolt
    "H2x"  # 41 alarm_count_charge_overcurrent
    "H2x"  # 42 Alarm count L1 DSG over current
    "H2x"  # 43 Alarm count L2 DSG over current
    "H2x"  # 44 alarm_count_discharge_short_circuit 
    "H2x"  # 45 Reset count
    "B3x"  # 46 State of Charge SOC confidence %
    "H2x"  # 47 Time to Full 
    "H2x"  # 48 Time to Empty
    "B3x"  # 49 State of Health SOH %
    "I"  # 50 Design Capacity
    "I"  # 51 Measured Capacity
    "h2x"  # 52 B+ terminal voltage (10mV)
)

# request cell voltages
fmt_0x4 = (
    "h2x"  # cell 1
    "h2x"
    "h2x"
    "h2x"
    "h2x"
    "h2x"
    "h2x"
    "h2x"
    "h2x"
    "h2x"
    "h2x"
    "h2x"
    "h2x"
    "h2x"
    "h2x"
    "h2x"  # cell 16
)

fmt_0x5 = (

)
LABELS_0x01 = [
    "lot_code", "firmware_version_major", "firmware_version_minor"
]

LABELS_0x02 = [
    "balancer_start_voltage",
    "delta_to_balance",
    "max_cells_to_balance",
    "charge_overtemp_threshold",
    "charge_overtemp_recovery",
    "charge_overtemp_delay",
    "charge_undertemp_threshold",
    "charge_undertemp_recovery",
    "charge_undertemp_delay",
    "discharge_overtemp_threshold",
    "discharge_overtemp_recovery",
    "discharge_overtemp_delay",
    "discharge_undertemp_threshold",
    "discharge_undertemp_recovery",
    "discharge_undertemp_delay",
    "cell_overvoltage_threshold",
    "cell_overvoltage_recovery_hysteresis",
    "cell_overvoltage_delay",
    "cell_undervoltage_threshold",
    "cell_undervoltage_recovery_hysteresis",
    "cell_undervoltage_delay",
    "charge_overcurrent_threshold",
    "charge_overcurrent_delay",
    "discharge_overcurrent_threshold",
    "discharge_overcurrent_delay",
    "fault_recovery_time_shared",
    "l2_discharge_overcurrent_threshold",
    "l2_discharge_overcurrent_delay",
    "l2_fet_overtemp_threshold",
    "l2_fet_overtemp_recovery",
    "l2_fet_overtemp_delay",
    "l3_short_circuit_threshold",
    "l3_short_circuit_delay",
    "l3_short_circuit_recovery",
    "pf_charge_overcurrent",
    "pf_charge_overcurrent_delay",
    "pf_discharge_overcurrent",
    "pf_discharge_overcurrent_delay_0",
    "pf_cell_overvoltage_threshold",
    "pf_cell_overvoltage_delay",
    "pf_cell_undervoltage_threshold",
    "pf_cell_undervoltage_delay",
    "design_capacity",
    "ntc1_active",
    "ntc2_active",
    "ntc3_active",
    "ntc4_active",
    "predischarge_timeout",
    "predischarge_target_percent",
    "predischarge_retry_time"
]

LABELS_0x03 = [
    "stack_voltage_10mV", "pack_current_mA", "remaining_capacity_mAh", "reserved",
    "cycle_count", "cell_balancer_status", "current_errors_1", "current_errors_2",
    "firmware_version_major", "firmware_version_minor", "soc_percent",
    "chg_fet_status", "dsg_fet_status", "chg_fet_command_1", "chg_fet_command_2",
    "dsg_switch_state", "cell_count", "ntc1_active", "ntc2_active", "ntc3_active",
    "ntc4_active", "ntc1_temp_0_1k", "ntc2_temp_0_1k", "ntc3_temp_0_1k", "ntc4_temp_0_1k",
    "active_cell_inputs", "session_max_voltage", "session_min_voltage",
    "session_max_chg_current", "session_max_dsg_current", "session_max_chg_power",
    "session_max_dsg_power", "alarm_chg_undertemp", "alarm_dsg_undertemp",
    "alarm_internal_undertemp", "alarm_chg_overtemp", "alarm_dsg_overtemp",
    "alarm_internal_overtemp", "alarm_fet_overtemp", "alarm_cell_undervolt",
    "alarm_cell_overvolt", "alarm_chg_overcurrent", "alarm_l1_dsg_overcurrent",
    "alarm_l2_dsg_overcurrent", "alarm_dsg_short_circuit", "reset_count",
    "soc_confidence_percent", "time_to_full", "time_to_empty", "soh_percent",
    "design_capacity", "measured_capacity", "b_plus_terminal_voltage_10mV"
]


@dataclass(frozen=True)
class RegisterDefinition:
    name: str
    target: bytes
    fmt: str
    scale: float = 1.0
    offset: float = 0.0
    lookup: Optional[Sequence[int]] = None
    min_value: float | int | None = None
    max_value: float | int | None = None


WRITABLE_REGISTERS = {
    "balancer_start_voltage": RegisterDefinition(
        name="balancer_start_voltage",
        target=b"\x00",
        fmt="<h2x",
        scale=0.0,
        min_value=0.0,
        max_value=5000.0,
    ),
    "delta_to_balance": RegisterDefinition(
        name="delta_to_balance",
        target=b"\x01",
        fmt="<B",
        min_value=0.0,
        max_value=255.0,
    ),
    "max_cells_to_balance": RegisterDefinition(
        name="max_cells_to_balance",
        target=b"\x02",
        fmt="<B3x",
        min_value=0,
        max_value=16,
    ),
    "charge_overtemp_threshold": RegisterDefinition(
        name="charge_overtemp_threshold",
        target=b"\x03",
        fmt="<b3x",
        min_value=-40,
        max_value=120,
    ),
    "charge_overtemp_recovery": RegisterDefinition(
        name="charge_overtemp_recovery",
        target=b"\x04",
        fmt="<b3x",
        min_value=-40,
        max_value=120,
    ),
    "charge_overtemp_delay": RegisterDefinition(
        name="charge_overtemp_delay",
        target=b"\x05",
        fmt="<B3x",
        min_value=0,
        max_value=255,
    ),
    "charge_undertemp_threshold": RegisterDefinition(
        name="charge_undertemp_threshold",
        target=b"\x06",
        fmt="<b3x",
        min_value=-40,
        max_value=120,
    ),
    "charge_undertemp_recovery": RegisterDefinition(
        name="charge_undertemp_recovery",
        target=b"\x07",
        fmt="<b3x",
        min_value=-40,
        max_value=120,
    ),
    "charge_undertemp_delay": RegisterDefinition(
        name="charge_undertemp_delay",
        target=b"\x08",
        fmt="<B3x",
        min_value=0,
        max_value=255,
    ),
    "discharge_overtemp_threshold": RegisterDefinition(
        name="discharge_overtemp_threshold",
        target=b"\x09",
        fmt="<b3x",
        min_value=-40,
        max_value=120,
    ),
    "discharge_overtemp_recovery": RegisterDefinition(
        name="discharge_overtemp_recovery",
        target=b"\x0a",
        fmt="<b3x",
        min_value=-40,
        max_value=120,
    ),
    "discharge_overtemp_delay": RegisterDefinition(
        name="discharge_overtemp_delay",
        target=b"\x0b",
        fmt="<B3x",
        min_value=0,
        max_value=255,
    ),
    "discharge_undertemp_threshold": RegisterDefinition(
        name="discharge_undertemp_threshold",
        target=b"\x0c",
        fmt="<b3x",
        min_value=-40,
        max_value=120,
    ),
    "discharge_undertemp_recovery": RegisterDefinition(
        name="discharge_undertemp_recovery",
        target=b"\x0d",
        fmt="<b3x",
        min_value=-40,
        max_value=120,
    ),
    "discharge_undertemp_delay": RegisterDefinition(
        name="discharge_undertemp_delay",
        target=b"\x0e",
        fmt="<b3x",
        min_value=0,
        max_value=255,
    ),
    "cell_overvoltage_threshold": RegisterDefinition(
        name="cell_overvoltage_threshold",
        target=b"\x0f",
        fmt="<B3x",
        min_value=20,
        max_value=110,
        scale=50.6
    ),
    "cell_overvoltage_recovery_hysteresis": RegisterDefinition(
        name="cell_overvoltage_recovery_hysteresis",
        target=b"\x10",
        fmt="<B3x",
        min_value=2,  # 50.6mv 110mv to
        max_value=20,
        scale=50.6
    ),
    "cell_overvoltage_delay": RegisterDefinition(
        name="cell_overvoltage_delay",
        target=b"\x11",
        fmt="<H2x",
        min_value=1,  # val *3.3 + 6.6
        max_value=2047,
        scale=3.3,
        offset=6.6
    ),

    "cell_undervoltage_threshold": RegisterDefinition(
        name="cell_undervoltage_threshold",
        target=b"\x12",
        fmt="<B3x",
        min_value=20,  # 50.6mv 110mv to
        max_value=90,
        scale=50.6
    ),
    "cell_undervoltage_recovery_threshold": RegisterDefinition(
        name="cell_undervoltage_recovery_hysteresis",
        target=b"\x13",
        fmt="<B3x",
        min_value=2,  # 50.6mv 110mv to
        max_value=20,
        scale=50.6
    ),
    "cell_undervoltage_delay": RegisterDefinition(
        name="cell_undervoltage_delay",
        target=b"\x14",
        fmt="<H2x",
        min_value=1,  # 50.6mv 110mv to
        max_value=2047,
        scale=3.3,
        offset=6.6
    ),
    "charge_overcurrent_threshold": RegisterDefinition(
        name="charge_overcurrent_threshold",
        target=b"\x15",
        fmt="<H2x",
        min_value=8,  # amps
        max_value=248,
    ),

    "charge_overcurrent_delay": RegisterDefinition(
        name="charge_overcurrent_delay",
        target=b"\x16",
        fmt="<H2x",
        min_value=1,  # amps
        max_value=127,
    ),

    "discharge_overcurrent_threshold": RegisterDefinition(
        name="discharge_overcurrent_threshold",
        target=b"\x17",
        fmt="<h2x",
        min_value=-3276,  # amps
        max_value=1,
    ),

    "discharge_overcurrent_delay": RegisterDefinition(
        name="discharge_overcurrent_delay",
        target=b"\x18",
        fmt="<B3x",
        min_value=0,  # amps
        max_value=255,
    ),
    "fault_recovery_time": RegisterDefinition(
        name="discharge_overcurrent_delay",
        target=b"\x19",
        fmt="<B3x",
        min_value=1,  # amps
        max_value=255,
    ),
    "l2_discharge_overcurrent_threshold": RegisterDefinition(
        name="l2_discharge_overcurrent_threshold",
        target=b"\x1a",
        fmt="<H2x",
        min_value=8,  # increments of 4?
        max_value=400,
    ),
    "l2_discharge_overcurrent_delay": RegisterDefinition(
        name="l2_discharge_overcurrent_delay",
        target=b"\x1b",
        fmt="<B3x",
        min_value=1,  # increments of 4?
        max_value=127,
        scale=3.3,  # 4000ms -6.6
        offset=6.6
    ),

    "l2_fet_overtemp_threshold": RegisterDefinition(
        name="l2_fet_overtemp_threshold",
        target=b"\x1c",
        fmt="<B3x",
        min_value=0,  # increments of 4?
        max_value=255
    ),

    "l2_fet_overtemp_recovery": RegisterDefinition(
        name="l2_fet_overtemp_recovery",
        target=b"\x1d",
        fmt="<B3x",
        min_value=0,  # increments of 4?
        max_value=150
    ),

    "l2_fet_overtemp_delay": RegisterDefinition(
        name="l2_fet_overtemp_delay",
        target=b"\x1e",
        fmt="<B3x",
        min_value=0,
        max_value=255,
    ),
    "l3_short_circuit_threshold": RegisterDefinition(
        name="l3_short_circuit_threshold",
        target=b"\x1f",
        fmt="<B3x",
        min_value=0,  # val - 1 * 15us
        max_value=15,
    ),
    "l3_short_circuit_delay": RegisterDefinition(
        name="l3_short_circuit_threshold",
        target=b"\x20",
        fmt="<B3x",
        min_value=1,  # val - 1 * 15us
        max_value=31,
    ),
    "l3_short_circuit_recovery": RegisterDefinition(
        name="l3_short_circuit_recovery",
        target=b"\x21",
        fmt="<B3x",
        min_value=0,  # val - 1 * 15us
        max_value=255,
    ),
    "pf_charge_overcurrent": RegisterDefinition(
        name="pf_charge_overcurrent",
        target=b"\x22",
        fmt="<h2x",
        min_value=-3276,  # val - 1 * 15us
        max_value=3276,
    ),
    "pf_charge_overcurrent_delay": RegisterDefinition(
        name="pf_charge_overcurrent_delay",
        target=b"\x23",
        fmt="<B3x",
        min_value=0,
        max_value=255,
    ),
    "pf_discharge_overcurrent": RegisterDefinition(
        name="pf_discharge_overcurrent",
        target=b"\x24",
        fmt="<h2x",
        min_value=-3276,  # val - 1 * 15us
        max_value=3276,
    ),
    "pf_discharge_overcurrent_delay": RegisterDefinition(
        name="pf_charge_overcurrent_delay",
        target=b"\x25",
        fmt="<B3x",
        min_value=0,
        max_value=255,
    ),
    "pf_cell_overvoltage_threshold": RegisterDefinition(
        name="pf_cell_overvoltage_threshold",
        target=b"\x26",
        fmt="<h2x",
        min_value=0,
        max_value=32767,
    ),
    "pf_cell_overvoltage_delay": RegisterDefinition(
        name="pf_cell_overvoltage_delay",
        target=b"\x27",
        fmt="<B3x",
        min_value=0,
        max_value=255,
    ),
    "pf_cell_undervoltage_threshold": RegisterDefinition(
        name="pf_cell_undervoltage_threshold",
        target=b"\x28",
        fmt="<h2x",
        min_value=0,
        max_value=32767,
    ),
    "pf_cell_undervoltage_delay": RegisterDefinition(
        name="pf_cell_undervoltage_delay",
        target=b"\x29",
        fmt="<B3x",
        min_value=0,
        max_value=255,
    ),
    "design_capacity": RegisterDefinition(
        name="design_capacity",
        target=b"\x2a",
        fmt="<I",
        min_value=0,
        max_value=4294967295,
    ),
    "ntc1_active": RegisterDefinition(
        name="ntc1_active",
        target=b"\x2b",
        fmt="<?3x",
        min_value=False,
        max_value=True,
    ),
    "ntc2_active": RegisterDefinition(
        name="ntc2_active",
        target=b"\x2c",
        fmt="<?3x",
        min_value=False,
        max_value=True,
    ),
    "ntc3_active": RegisterDefinition(
        name="ntc3_active",
        target=b"\x2d",
        fmt="<?3x",
        min_value=False,
        max_value=True,
    ),
    "ntc4_active": RegisterDefinition(
        name="ntc4_active",
        target=b"\x2e",
        fmt="<?3x",
        min_value=False,
        max_value=True,
    ),
    # x2f is reserved
    "fet_command": RegisterDefinition(
        name="ntc4_active",
        target=b"\x30",
        fmt="<B3x",
        min_value=0,
        # 0 charge off discharge off
        # 1 charge off, discharge on
        # 2 charge onn, discharge off
        # 3 charge on, discharge on
        max_value=3,
    ),

    "pre_discharge_timeout": RegisterDefinition(
        name="pre_discharge_timeout",
        target=b"\x31",
        fmt="<I",
        min_value=200,
        max_value=10000,
    ),

    "pre_discharge_percent": RegisterDefinition(
        name="pre_discharge_timeout",
        target=b"\x31",
        fmt="<I",
        min_value=200,
        max_value=10000,
    ),



}

# u8 -> B3x
# i8 -> b3x
# u16-> H2x
# i16 -> h2x
# u32 -> I
# i32 -> i
