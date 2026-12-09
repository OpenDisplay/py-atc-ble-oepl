"""What an image upload leaves the tag advertising."""

import zlib

from PIL import Image
from test_firmware import ScriptedTag

from py_atc_ble_oepl import image_crc
from py_atc_ble_oepl.imaging.encoding import convert_image_to_bytes
from py_atc_ble_oepl.imaging.uploader import BLEImageUploader


async def test_upload_records_the_data_version_it_sent():
    image = Image.new("RGB", (8, 8), "white")
    # The tag already shows it, so the transfer ends after the announcement.
    uploader = BLEImageUploader(ScriptedTag("00C8"), ScriptedTag.mac_address)
    assert uploader.data_ver is None
    assert await uploader.upload_image_block_based(image, color_scheme=0)

    _, payload = convert_image_to_bytes(image, 0, compressed=True)
    assert uploader.data_ver == zlib.crc32(payload)
    assert image_crc(uploader.data_ver) != image_crc(0)


async def test_failed_upload_records_nothing():
    uploader = BLEImageUploader(ScriptedTag(), ScriptedTag.mac_address)
    assert not await uploader.upload_image_block_based(Image.new("RGB", (8, 8)), color_scheme=0)
    assert uploader.data_ver is None
