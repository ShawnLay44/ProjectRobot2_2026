"""Face result processing shared by the simulator and serial monitor."""

from __future__ import annotations

from dataclasses import dataclass

from host.k210_protocol import FACE_UNKNOWN, PACKET_INVALID, face_id_from_packet
from host.privacy import hash_face_record


DEFAULT_FACE_TO_NUMBER = {
    0: "1",
    1: "2",
    2: "3",
}


@dataclass(frozen=True)
class FaceEvent:
    face_id: int
    display_value: str
    status: str
    digest: str | None


class FaceSession:
    """Convert K210 face IDs into display values and protected records."""

    def __init__(
        self,
        secret: str | bytes,
        mapping: dict[int, str] | None = None,
    ) -> None:
        self._secret = secret
        self._mapping = dict(mapping or DEFAULT_FACE_TO_NUMBER)

    def handle_packet(self, packet: str) -> FaceEvent:
        return self.handle_face_id(face_id_from_packet(packet))

    def handle_face_id(self, face_id: int) -> FaceEvent:
        if face_id >= 0:
            display_value = self._mapping.get(face_id, "?")
            if face_id in self._mapping:
                status = "recognised"
                digest = hash_face_record(face_id, self._secret)
            else:
                status = "unmapped"
                digest = None
        elif face_id == FACE_UNKNOWN:
            display_value = "?"
            status = "unknown"
            digest = None
        elif face_id == PACKET_INVALID:
            display_value = "!"
            status = "invalid"
            digest = None
        else:
            raise ValueError("unsupported face ID: {}".format(face_id))

        return FaceEvent(
            face_id=face_id,
            display_value=display_value,
            status=status,
            digest=digest,
        )

