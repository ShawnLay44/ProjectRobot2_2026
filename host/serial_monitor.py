"""Monitor face events sent by the micro:bit over USB serial."""

from __future__ import annotations

import argparse
import os

from host.face_session import FaceSession


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Display face IDs and keyed hashes from a micro:bit.",
    )
    parser.add_argument(
        "--port",
        required=True,
        help="USB serial port, for example COM3",
    )
    parser.add_argument(
        "--baud",
        type=int,
        default=115200,
        help="USB serial baud rate; default: 115200",
    )
    return parser


def main() -> None:
    args = build_parser().parse_args()

    try:
        import serial
    except ImportError as exc:
        raise SystemExit(
            "pyserial is required: python -m pip install -r requirements.txt"
        ) from exc

    secret = os.environ.get("FACE_HASH_SECRET")
    if not secret:
        raise SystemExit(
            "Set FACE_HASH_SECRET before starting the monitor."
        )

    session = FaceSession(secret)
    print("Listening on {} at {} baud".format(args.port, args.baud))
    print("Press Ctrl+C to stop.")

    with serial.Serial(args.port, args.baud, timeout=1) as connection:
        while True:
            raw_line = connection.readline()
            if not raw_line:
                continue

            line = raw_line.decode("utf-8", errors="replace").strip()
            if not line.startswith("FACE,"):
                continue

            try:
                face_id = int(line.split(",", 1)[1])
            except (ValueError, IndexError):
                continue

            event = session.handle_face_id(face_id)
            digest = event.digest or "-"
            print(
                "face_id={:<3} display={:<3} status={:<11} digest={}".format(
                    event.face_id,
                    event.display_value,
                    event.status,
                    digest,
                )
            )


if __name__ == "__main__":
    main()

