"""Print every line received from the micro:bit USB serial port."""

from __future__ import annotations

import argparse
import time

from host.serial_monitor import find_microbit_port


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Print raw micro:bit USB serial output for debugging.",
    )
    parser.add_argument(
        "--port",
        default=None,
        help="USB serial port; auto-detected when omitted",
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
        from serial.tools import list_ports
    except ImportError as exc:
        raise SystemExit(
            "pyserial is required: python -m pip install -r requirements.txt"
        ) from exc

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
                        "Raw serial monitor on {} at {} baud".format(
                            port, args.baud
                        ),
                        flush=True,
                    )
                    while True:
                        raw_line = connection.readline()
                        if not raw_line:
                            continue
                        line = raw_line.decode(
                            "utf-8", errors="replace"
                        ).rstrip()
                        print("RX: {!r}".format(line), flush=True)
            except serial.SerialException as exc:
                print(
                    "Serial connection interrupted: {}".format(exc),
                    flush=True,
                )
                print("Waiting for the micro:bit to reconnect...", flush=True)
                time.sleep(0.5)
    except KeyboardInterrupt:
        print("\nRaw serial monitor stopped.")


if __name__ == "__main__":
    main()
