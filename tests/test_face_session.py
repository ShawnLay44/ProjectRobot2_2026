from __future__ import annotations

import unittest

from host.face_session import FaceSession


class FaceSessionTests(unittest.TestCase):
    def setUp(self) -> None:
        self.session = FaceSession("course-secret")

    def test_face_to_number_mapping(self) -> None:
        expected = {
            "$08Y00#": "1",
            "$08Y01#": "2",
            "$08Y02#": "3",
        }
        for packet, display_value in expected.items():
            with self.subTest(packet=packet):
                event = self.session.handle_packet(packet)
                self.assertEqual(event.display_value, display_value)
                self.assertEqual(event.status, "recognised")
                self.assertIsNotNone(event.digest)

    def test_unknown_and_invalid_events(self) -> None:
        unknown = self.session.handle_packet("$08N#")
        invalid = self.session.handle_packet("bad packet")

        self.assertEqual(unknown.status, "unknown")
        self.assertIsNone(unknown.digest)
        self.assertEqual(invalid.status, "invalid")
        self.assertIsNone(invalid.digest)

    def test_unmapped_face_is_not_hashed(self) -> None:
        event = self.session.handle_packet("$08Y99#")
        self.assertEqual(event.display_value, "?")
        self.assertEqual(event.status, "unmapped")
        self.assertIsNone(event.digest)


if __name__ == "__main__":
    unittest.main()

