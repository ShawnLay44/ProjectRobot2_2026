import importlib.util
import sys
import types
import unittest
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]


def load_task2_module():
    """Import the micro:bit file on a desktop by supplying a tiny stub."""
    if "microbit" not in sys.modules:
        fake_microbit = types.ModuleType("microbit")

        class DummyDisplay:
            def clear(self):
                pass

            def show(self, value):
                pass

        class DummyUart:
            def init(self, **kwargs):
                pass

            def read(self):
                return b""

        fake_microbit.display = DummyDisplay()
        fake_microbit.pin1 = object()
        fake_microbit.pin2 = object()
        fake_microbit.running_time = lambda: 0
        fake_microbit.sleep = lambda milliseconds: None
        fake_microbit.uart = DummyUart()
        sys.modules["microbit"] = fake_microbit

    path = PROJECT_ROOT / "tasks" / "task2_face_recognition.py"
    spec = importlib.util.spec_from_file_location("task2_face_recognition", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class ParseFaceBodyTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.module = load_task2_module()

    def test_mapping_table_is_explicit(self):
        self.assertEqual(
            self.module.FACE_NUMBERS,
            {0: "1", 1: "2"},
        )

    def test_registered_slots_map_to_numbers(self):
        for slot, expected in ((0, "1"), (1, "2")):
            with self.subTest(slot=slot):
                body = ("08Y{:02d}".format(slot)).encode("ascii")
                self.assertEqual(
                    self.module.parse_face_body(body),
                    (expected, slot),
                )

    def test_supplied_k210_trailing_comma_is_accepted(self):
        self.assertEqual(
            self.module.parse_face_body(b"08Y00,"),
            ("1", 0),
        )
        self.assertEqual(
            self.module.parse_face_body(b"08Y01,"),
            ("2", 1),
        )
        self.assertEqual(
            self.module.parse_face_body(b"08Y02,"),
            ("?", None),
        )

    def test_no_match_displays_unknown_without_event_slot(self):
        self.assertEqual(
            self.module.parse_face_body(b"08N"),
            ("?", None),
        )
        self.assertEqual(
            self.module.parse_face_body(b"08N,"),
            ("?", None),
        )

    def test_unmapped_recognised_slot_displays_unknown(self):
        self.assertEqual(
            self.module.parse_face_body(b"08Y02"),
            ("?", None),
        )
        self.assertEqual(
            self.module.parse_face_body(b"08Y99,"),
            ("?", None),
        )

    def test_malformed_bodies_are_rejected(self):
        malformed = (
            b"",
            b"08",
            b"09Y00",
            b"08X00",
            b"08Y0",
            b"08Y000",
            b"08YAB",
            b"08Y-1",
            b"08N00",
            b"08Y00,,",
        )
        for body in malformed:
            with self.subTest(body=body):
                self.assertIsNone(self.module.parse_face_body(body))


class FrameAssemblerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.module = load_task2_module()

    @staticmethod
    def collect(assembler, data):
        frames = []
        for value in data:
            frame = assembler.feed(value)
            if frame is not None:
                frames.append(frame)
        return frames

    def test_extracts_multiple_frames_and_ignores_noise(self):
        assembler = self.module.FrameAssembler()
        frames = self.collect(assembler, b"noise$08Y00,#xx$08Y01,#$08N,#")
        self.assertEqual(
            frames,
            [b"08Y00,", b"08Y01,", b"08N,"],
        )

    def test_latest_dollar_resynchronises_partial_frame(self):
        assembler = self.module.FrameAssembler()
        frames = self.collect(assembler, b"$broken$08Y02,#")
        self.assertEqual(frames, [b"08Y02,"])

    def test_oversized_frame_is_discarded_until_terminator(self):
        assembler = self.module.FrameAssembler()
        frames = self.collect(
            assembler,
            b"$08Y0012345678#$08Y01,#",
        )
        self.assertEqual(frames, [b"08Y01,"])

    def test_terminator_without_start_is_ignored(self):
        assembler = self.module.FrameAssembler()
        frames = self.collect(assembler, b"garbage#also ignored$08N,#")
        self.assertEqual(frames, [b"08N,"])


if __name__ == "__main__":
    unittest.main()
