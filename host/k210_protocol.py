"""Parser for the Yahboom K210 face-recognition serial protocol."""

from __future__ import annotations


FACE_CLASS = "08"
FACE_UNKNOWN = -1
PACKET_INVALID = -2


class FacePacketError(ValueError):
    """Raised when a K210 packet is structurally invalid."""


def parse_face_packet(packet: str) -> int:
    """Return a face ID or -1 when no registered face matched.

    The expected form is ``$08Yxx#``. The official MakeCode extension
    treats a ``$08N...#`` packet as an unknown face and maps malformed
    or unrelated packets to -2.
    """
    if not isinstance(packet, str):
        raise TypeError("packet must be a string")

    packet = packet.strip()
    if not packet.startswith("$") or not packet.endswith("#"):
        raise FacePacketError("packet must start with '$' and end with '#'")

    body = packet[1:-1]
    if len(body) < 3:
        raise FacePacketError("packet is too short")
    if body[:2] != FACE_CLASS:
        raise FacePacketError("packet is not a face-recognition result")

    status = body[2]
    if status == "N":
        return FACE_UNKNOWN
    if status != "Y":
        raise FacePacketError("unexpected recognition status")
    if len(body) != 5:
        raise FacePacketError("recognised face packet must contain two digits")

    face_id_text = body[3:5]
    if not face_id_text.isdigit():
        raise FacePacketError("face ID must contain two digits")

    return int(face_id_text)


def face_id_from_packet(packet: str) -> int:
    """Return a parsed ID or -2 without raising for malformed input."""
    try:
        return parse_face_packet(packet)
    except (FacePacketError, TypeError):
        return PACKET_INVALID


def extract_frames(rx_buffer: str) -> tuple[list[str], str]:
    """Extract complete ``#``-terminated frames from a serial buffer.

    Data received before the most recent ``$`` is treated as noise.
    """
    frames: list[str] = []

    while "#" in rx_buffer:
        chunk, rx_buffer = rx_buffer.split("#", 1)
        start = chunk.rfind("$")
        if start >= 0:
            frames.append(chunk[start:] + "#")

    return frames, rx_buffer

