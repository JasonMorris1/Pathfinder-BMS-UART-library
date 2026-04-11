START_BYTE = b'\xFE'
STOP_BYTE = b'\xFD'

REQ_MFD_DATA = b'\x01'
REQ_ALL_SETTINGS = b'\x02'
REQ_BASIC_INFO = b'\x03'
REQ_CELL_VOLTS = b'\x04'
REQ_DEV_NAME = b'\x05'

READ_MFG_NAME = b'\x16'
READ_MFG_NAME = b'\x16'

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
