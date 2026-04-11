import struct
import time
import serial
from collections import namedtuple
from locale import format_string
from bms_definitions import *


def main():
    ser = serial.Serial('COM4', 115200, timeout=10)
    ser.write(frame_message(REQ_CELL_VOLTS))
    message = ser.read_until(EOT_BYTE)
    process_message(message, fmt_0x4)


if __name__ == "__main__":
    main()


def process_message(message: bytes, fmt: str):
    # message = ser.read_until(EOT_BYTE)
    start_index = message.find(SOT_BYTE)
    stop_index = message.find(EOT_BYTE)

    # BMSData2 = namedtuple("BMSData2", LABELS_0x02)

    checksum_bytes = message[stop_index - 2: stop_index]

    payload = message[start_index + 1: stop_index - 2]
    payload_len = (len(payload[2:]))
    expected_bytes = struct.calcsize(fmt)
    print("expected bytes: " + str(expected_bytes == payload_len))
    print(payload)
    data = (struct.unpack(fmt, payload[2:]))

    print(data)
    # data = BMSData2(*data)

    # print("\n--- BMS DATA REPORT 0x02 Request all settigns ---")
    # for i, (field, value) in enumerate(data._asdict().items()):
    #     print(f"[{i:02d}] {field:35}: {value}")
    # # print(data)

    if checksum_bytes == crc16_ccitt(payload):
        print("OK")
    else:
        print("Error")


def crc16_ccitt(data: bytes) -> bytes:
    crc = 0x0000  # Initial value
    for byte in data:
        crc ^= byte << 8
        for _ in range(8):
            if (crc & 0x8000) > 0:
                # Polynomial 0x1021 (without the leading x^16 bit)
                crc = (crc << 1) ^ 0x1021
            else:
                crc <<= 1
            crc &= 0xFFFF  # Ensure the value stays within 16 bits
    return crc.to_bytes(2, byteorder='big')


def frame_message(message: bytes) -> bytes:
    # 1. Calculate the checksum of the payload
    # (Assuming the crc16_ccitt function we discussed)
    len_bytes = len(message).to_bytes(1, byteorder='big')
    message = len_bytes + message
    checksum = crc16_ccitt(message)

    # 2. Construct the full frame: [Start][Payload][Checksum][Stop]
    full_message = START_BYTE + message + checksum + STOP_BYTE

    return full_message

# # The datasheet specifies: 115200 baud, 8-N-1
# ser = serial.Serial('COM4', 115200, timeout=10)
#
# # The message breakdown from the datasheet:
# # Start (FE) | Length (01) | Opcode (05) | Checksum (63 94) | Stop (FD)
#
# print("\n--- BMS DATA REPORT 0x02 Request all settigns ---")
# for i, (field, value) in enumerate(data._asdict().items()):
#     print(f"[{i:02d}] {field:35}: {value}")
#
# else:
#     print("Error")
#
# ser.close()
