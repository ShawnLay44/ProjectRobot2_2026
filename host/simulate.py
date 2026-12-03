"""Run the face-recognition software pipeline without hardware."""

from __future__ import annotations

import os

from host.face_session import FaceSession


DEFAULT_PACKETS = [
    "$08Y00#",
    "$08Y01#",
    "$08Y02#",
    "$08N#",
    "$08Y99#",
    "$09Y00#",
    "noise",
]


def main() -> None:
    secret = os.environ.get(
        "FACE_HASH_SECRET",
        "development-only-secret-change-me",
    )
    session = FaceSession(secret)

    print("packet        face_id  display  status      digest")
    print("-" * 88)

    for packet in DEFAULT_PACKETS:
        event = session.handle_packet(packet)
        digest = event.digest or "-"
        print(
            "{:<13} {:<8} {:<8} {:<11} {}".format(
                packet,
                event.face_id,
                event.display_value,
                event.status,
                digest,
            )
        )


if __name__ == "__main__":
    main()

