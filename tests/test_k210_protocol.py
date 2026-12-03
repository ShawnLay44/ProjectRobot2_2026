from __future__ import annotations

import unittest

from host.k210_protocol import (
    FACE_UNKNOWN,
    PACKET_INVALID,
    FacePacketError,
    extract_frames,
    face_id_from_packet,
    parse_face_packet,
)


class K210ProtocolTests(unittest.TestCase):
    def test_registered_faces(self) -> None:
        self.assertEqual(parse_face_packet("$08Y00#"), 0)
        self.assertEqual(parse_face_packet("$08Y01#"), 1)
        self.assertEqual(parse_face_packet("$08Y02#"), 2)

    def test_unknown_face(self) -> None:
        self.assertEqual(parse_face_packet("$08N#"), FACE_UNKNOWN)
        self.assertEqual(parse_face_packet("$08N00#"), FACE_UNKNOWN)

    def test_malformed_packets_map_to_invalid(self) -> None:
        invalid_packets = [
            "",
            "noise",
            "$08Y00",
            "$08Y0#",
            "$08YAB#",
            "$09Y00#",
            "$08X00#",
        ]
        for packet in invalid_packets:
            with self.subTest(packet=packet):
                self.assertEqual(face_id_from_packet(packet), PACKET_INVALID)

    def test_parser_raises_for_invalid_packet(self) -> None:
        with self.assertRaises(FacePacketError):
            parse_face_packet("$08Y00")

    def test_extracts_multiple_frames_with_noise(self) -> None:
        frames, remainder = extract_frames(
            "noise$08Y00#junk$08Y01#partial"
        )
        self.assertEqual(frames, ["$08Y00#", "$08Y01#"])
        self.assertEqual(remainder, "partial")


if __name__ == "__main__":
    unittest.main()

