"""BLE advertising data model."""

from dataclasses import dataclass
from enum import IntEnum

# Set when a version 2 advertisement carries the image CRC and wake reason
# after the counter. The firmware version cannot say so: ATC_BLE_OEPL and its
# variants number their versions independently.
CAPABILITY_ADV_EXTENDED = 0x0200

# What a tag advertises while it shows nothing it was sent: after a reboot, or
# while it draws its own status screen. The CRC of a dataVer of zero.
BLANK_IMAGE_CRC = 0x313E


class WakeReason(IntEnum):
    """Why the tag last woke, as the low nibble of the advertised wake byte.

    0 to 6 are OEPL's own wake reasons; 7 to 10 stand in for the ones OEPL
    numbers from 0xE0, which do not fit a nibble. 11 to 15 are unassigned.
    """

    TIMED = 0  # Nothing pending
    BOOT = 1
    GPIO = 2
    NFC = 3
    BUTTON1 = 4
    BUTTON2 = 5
    BUTTON3 = 6
    FAILED_OTA_FW = 7
    FIRST_BOOT = 8
    NETWORK_SCAN = 9
    WATCHDOG_RESET = 10


def image_crc(data_ver: int) -> int:
    """Return the CRC a tag advertises while it shows the image sent with *data_ver*.

    CRC-16/CCITT-FALSE (poly 0x1021, init 0xFFFF, no reflection, no final XOR)
    over the eight bytes of dataVer, little-endian as the tag stores it.
    """
    crc = 0xFFFF
    for byte in data_ver.to_bytes(8, "little"):
        crc ^= byte << 8
        for _ in range(8):
            crc = ((crc << 1) ^ 0x1021) & 0xFFFF if crc & 0x8000 else (crc << 1) & 0xFFFF
    return crc


@dataclass
class AdvertisingData:
    """Parsed BLE advertising data from ATC devices.

    Attributes:
        battery_mv: Battery voltage in millivolts
        battery_pct: Battery percentage (0-100)
        temperature: Temperature in Celsius (None for version 1)
        hw_type: Hardware type identifier
        fw_version: Firmware version number
        version: Advertising data format version (1 or 2)
        capabilities: The tag's capability bits
        image_crc: CRC of the dataVer of the image on the panel (see
            ``image_crc()``); ``BLANK_IMAGE_CRC`` when it shows nothing it was
            sent. None unless the tag sets ``CAPABILITY_ADV_EXTENDED``.
        wake_reason: Why the tag last woke: a ``WakeReason``, or a plain int
            for a code this library does not know yet. None as for image_crc.
        wake_counter: A 4-bit count of wake events. An advertisement cannot be
            acknowledged, so two taps in a row are told apart by this changing,
            and a receiver reacts to a change of reason or counter rather than
            to the value. Zero together with ``WakeReason.TIMED`` means nothing
            is pending. None as for image_crc.
    """

    battery_mv: int
    battery_pct: int
    temperature: int | None
    hw_type: int
    fw_version: int
    version: int
    capabilities: int = 0
    image_crc: int | None = None
    wake_reason: WakeReason | int | None = None
    wake_counter: int | None = None
