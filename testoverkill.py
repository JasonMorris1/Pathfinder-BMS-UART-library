import logging
import struct
import time
from dataclasses import dataclass
from typing import Optional, Sequence

import serial
from pathfinder_definitions import *

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
LOGGER = logging.getLogger(__name__)


@dataclass(frozen=True)
class FieldDefinition:
    name: str
    scale: float = 1.0
    offset: float = 0.0
    lookup: Optional[Sequence[float]] = None

    def decode(self, raw_value):

        if isinstance(raw_value, bool):
            return raw_value

        if self.lookup is not None:
            if not 0 <= raw_value < len(self.lookup):
                print(raw_value)
                LOGGER.warning(
                    "Lookup index out of range for %s: %s", self.name, raw_value
                )
                return None
            return self.lookup[raw_value]
        return round((raw_value * self.scale + self.offset), 3)


@dataclass(frozen=True)
class MessageDefinition:
    name: str
    opcode: bytes
    fmt: str
    fields: Sequence[FieldDefinition]


def build_field_definitions(
        labels: Sequence[str],
        overrides: Optional[dict[str, dict]] = None,
) -> tuple[FieldDefinition, ...]:
    overrides = overrides or {}
    return tuple(FieldDefinition(label, **overrides.get(label, {})) for label in labels)


CELL_VOLTAGE_FIELDS = tuple(
    FieldDefinition(f"cell_{index}_voltage_v", scale=0.001)
    for index in range(1, 17)
)

ALL_SETTINGS_FIELDS = build_field_definitions(
    LABELS_0x02,
    overrides={
        "balancer_start_voltage": {"scale": 0.001},
        "cell_overvoltage_threshold": {"scale": 0.0506},
        "cell_overvoltage_recovery_hysteresis": {"scale": 0.0506},
        "cell_undervoltage_threshold": {"scale": 0.0506},
        "cell_overvoltage_delay": {"scale": 3.3, "offset": 6.6},
        "cell_undervoltage_delay": {"scale": 3.3, "offset": 6.6},
        "charge_overcurrent_delay": {"scale": 3.3, "offset": 6.6},
        "discharge_overcurrent_delay": {"scale": 3.3, "offset": 6.6},
        "l2_discharge_overcurrent_delay": {"scale": 3.3, "offset": 6.6},
        "cell_undervoltage_recovery_hysteresis": {"scale": 0.0506},
        "l3_short_circuit_threshold": {"scale": 2},
        "design_capacity": {"scale": 0.001}

    },
)

BASIC_INFO_FIELDS = build_field_definitions(
    LABELS_0x03,
    overrides={
        "stack_voltage_10mV": {"scale": 0.01},
        "b_plus_terminal_voltage_10mV": {"scale": 0.01},
        "ntc1_temp_0_1k": {"scale": 0.1, "offset": -273.15},
        "ntc2_temp_0_1k": {"scale": 0.1, "offset": -273.15},
        "ntc3_temp_0_1k": {"scale": 0.1, "offset": -273.15},
        "ntc4_temp_0_1k": {"scale": 0.1, "offset": -273.15},
    },
)

CELL_VOLTAGES = MessageDefinition(
    "cell voltages", REQ_CELL_VOLTS, fmt_0x4, CELL_VOLTAGE_FIELDS
)
ALL_SETTINGS = MessageDefinition(
    "all settings", REQ_ALL_SETTINGS, fmt_0x02, ALL_SETTINGS_FIELDS
)
BASIC_INFO = MessageDefinition("basic info", REQ_BASIC_INFO, fmt_0x03, BASIC_INFO_FIELDS)

MIN_FRAME_SIZE = 5
SERIAL_TIMEOUT_SECONDS = 3
REQUEST_PAUSE_SECONDS = 0.1
POLL_INTERVAL_SECONDS = 0.01


def crc16_ccitt(data: bytes) -> bytes:
    crc = 0x0000
    for byte in data:
        crc ^= byte << 8
        for _ in range(8):
            if crc & 0x8000:
                crc = (crc << 1) ^ 0x1021
            else:
                crc <<= 1
            crc &= 0xFFFF
    return crc.to_bytes(2, byteorder="big")


def write_reg(target: bytes, data: bytes, ser: serial.Serial) -> bytes:
    message = WRITE_REGISTER + target + data
    message = frame_message(message)
    ser.reset_output_buffer()
    print(message.hex())
    ser.write(message)
    time.sleep(2)
    result = ser.read_all()
    print(result.hex(' '))



def frame_message(message: bytes) -> bytes:
    payload = len(message).to_bytes(1, byteorder="big") + message
    checksum = crc16_ccitt(payload)
    return START_BYTE + payload + checksum + STOP_BYTE


def process_message(message: bytes, definition: MessageDefinition) -> Optional[tuple]:
    start_index = message.find(SOT_BYTE)
    if start_index == -1:
        LOGGER.warning("Malformed %s frame: missing start byte", definition.name)
        return None

    if len(message) < start_index + MIN_FRAME_SIZE:
        LOGGER.warning("Malformed %s frame: frame too short", definition.name)
        return None

    len_byte = message[start_index + 1: start_index + 2]
    declared_length = struct.unpack("<B", len_byte)[0]
    stop_index = start_index + declared_length + 4

    if len(message) <= stop_index:
        LOGGER.warning("Malformed %s frame: truncated frame", definition.name)
        return None

    frame = message[start_index: stop_index + 1]
    if frame[-1:] != EOT_BYTE:
        LOGGER.warning("Malformed %s frame: invalid stop byte", definition.name)
        return None

    checksum_bytes = frame[-3:-1]
    payload = frame[1:-3]
    if len(payload) < 2:
        LOGGER.warning("Malformed %s frame: payload too short", definition.name)
        return None

    opcode = payload[1:2]
    body = payload[2:]
    expected_body_size = struct.calcsize(definition.fmt)

    actual_length = len(payload) - 1
    if declared_length != actual_length:
        LOGGER.warning(
            "Malformed %s frame: declared payload length %s does not match %s",
            definition.name,
            declared_length,
            actual_length,
        )
        return None

    if opcode != definition.opcode:
        LOGGER.warning(
            "Unexpected opcode for %s: got %s expected %s",
            definition.name,
            opcode.hex(),
            definition.opcode.hex(),
        )
        return None

    if len(body) != expected_body_size:
        LOGGER.warning(
            "Malformed %s frame: body length %s does not match expected %s",
            definition.name,
            len(body),
            expected_body_size,
        )
        return None

    if checksum_bytes != crc16_ccitt(payload):
        LOGGER.warning("Bad checksum for %s frame", definition.name)
        return None

    return struct.unpack(definition.fmt, body)


def decode_values(
        raw_values: Sequence[object], field_definitions: Sequence[FieldDefinition]
) -> dict[str, object]:
    if len(raw_values) != len(field_definitions):
        raise ValueError("Field definitions do not match unpacked values")

    return {
        field_definition.name: field_definition.decode(raw_value)
        for field_definition, raw_value in zip(field_definitions, raw_values)
    }


def read_frame(ser: serial.Serial, timeout: float = SERIAL_TIMEOUT_SECONDS) -> bytes:
    start_time = time.time()
    while time.time() - start_time < timeout:
        if ser.in_waiting:
            return ser.read_all()
        time.sleep(POLL_INTERVAL_SECONDS)
    return b""


def send_request(ser: serial.Serial, definition: MessageDefinition) -> dict[str, object] | None:
    ser.reset_input_buffer()
    ser.write(frame_message(definition.opcode))
    time.sleep(REQUEST_PAUSE_SECONDS)
    response = read_frame(ser)

    if not response:
        LOGGER.warning("Timed out waiting for %s response", definition.name)
        return None

    raw_values = process_message(response, definition)
    if raw_values is None:
        LOGGER.warning("Failed to decode %s response: %s", definition.name, response.hex())
        return None
    return decode_values(raw_values, definition.fields)


def main() -> None:
    definitions = (CELL_VOLTAGES, ALL_SETTINGS, BASIC_INFO)

    with serial.Serial("COM14", 115200, timeout=SERIAL_TIMEOUT_SECONDS) as ser:
        # "pre_discharge_timeout": RegisterDefinition(
        #     name="pre_discharge_timeout",
        #     target=b"\x31",
        #     fmt="<I",
        #     min_value=200,
        #     max_value=10000,
        # ),

        target = b"\x31"
        testd = struct.pack("<I", 200)
        write_reg(target, testd, ser)



        # "l2_discharge_overcurrent_threshold": RegisterDefinition(
        #     name="l2_discharge_overcurrent_threshold",
        #     target=b"\x1a",
        #     fmt="<B3x",
        #     min_value=2,  # amps
        #     max_value=100,
        # ),

        # "discharge_overcurrent_threshold": RegisterDefinition(
        #     name="discharge_overcurrent_threshold",
        #     target=b"\x17",
        #     fmt="<h2x",
        #     min_value=-3276,  # amps
        #     max_value=1,
        # ),


        # data = b'\x00\x00\x00\x00'
        #write_reg(target, testd,ser)

        # for definition in definitions:
        #     result = send_request(ser, definition)
        #     print(f"{definition.name}: {result}")
        #     time.sleep(1)


if __name__ == "__main__":
    main()
