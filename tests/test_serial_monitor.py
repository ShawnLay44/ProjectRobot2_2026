from __future__ import annotations

from types import SimpleNamespace
import unittest

from host.serial_monitor import find_microbit_port


def fake_list_ports_module(*ports):
    return SimpleNamespace(comports=lambda: list(ports))


class SerialMonitorTests(unittest.TestCase):
    def test_finds_microbit_by_usb_vid_and_pid(self) -> None:
        other = SimpleNamespace(vid=0x1234, pid=0x5678, device="COM3")
        microbit = SimpleNamespace(vid=0x0D28, pid=0x0204, device="COM9")

        self.assertEqual(
            find_microbit_port(fake_list_ports_module(other, microbit)),
            "COM9",
        )

    def test_returns_none_when_microbit_is_not_connected(self) -> None:
        other = SimpleNamespace(vid=0x1234, pid=0x5678, device="COM3")

        self.assertIsNone(find_microbit_port(fake_list_ports_module(other)))


if __name__ == "__main__":
    unittest.main()
