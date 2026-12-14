"""Monitor face events sent by the micro:bit over USB serial."""

from __future__ import annotations

import argparse
import os
import time

from host.face_session import FaceSession


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Display face IDs and keyed hashes from a micro:bit.",
    )
    parser.add_argument(
        "--port",
        default=None,
        help="USB serial port, for example COM9; auto-detected when omitted",
    )
    parser.add_argument(
        "--baud",
        type=int,
        default=115200,
        help="USB serial baud rate; default: 115200",
    )
    return parser


def find_microbit_port(list_ports_module) -> str | None:
    """Return the micro:bit serial port when one is connected."""
    for port in list_ports_module.comports():
        if port.vid == 0x0D28 and port.pid == 0x0204:
            return port.device
    return None


def main() -> None:
    args = build_parser().parse_args()

    try:
        import serial
        from serial.tools import list_ports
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
    print("Press Ctrl+C to stop.")

    try:
        while True:
            port = args.port or find_microbit_port(list_ports)
            if not port:
                print("Waiting for a micro:bit USB serial port...", flush=True)
                time.sleep(1)
                continue

            try:
                with serial.Serial(port, args.baud, timeout=1) as connection:
                    print(
                        "Listening on {} at {} baud".format(port, args.baud),
                        flush=True,
                    )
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
                            "face_id={:<3} display={:<3} status={:<11} digest={}"
                            .format(
                                event.face_id,
                                event.display_value,
                                event.status,
                                digest,
                            ),
                            flush=True,
                        )
            except serial.SerialException as exc:
                print(
                    "Serial connection interrupted: {}".format(exc),
                    flush=True,
                )
                print("Waiting for the micro:bit to reconnect...", flush=True)
                time.sleep(0.5)
    except KeyboardInterrupt:
        print("\nSerial monitor stopped.")


if __name__ == "__main__":
    main()

