"""Print every line received from the micro:bit USB serial port."""

from __future__ import annotations

import argparse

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

    port = args.port or find_microbit_port(list_ports)
    if not port:
        raise SystemExit(
            "No micro:bit serial port found. Check the USB data cable."
        )

    print("Raw serial monitor on {} at {} baud".format(port, args.baud))
    print("Press Ctrl+C to stop.")

    try:
        with serial.Serial(port, args.baud, timeout=1) as connection:
            while True:
                raw_line = connection.readline()
                if not raw_line:
                    continue
                line = raw_line.decode("utf-8", errors="replace").rstrip()
                print("RX: {!r}".format(line), flush=True)
    except serial.SerialException as exc:
        raise SystemExit(
            "Could not open {}. Close Mu Editor or another serial monitor."
            .format(port)
        ) from exc
    except KeyboardInterrupt:
        print("\nRaw serial monitor stopped.")


if __name__ == "__main__":
    main()
