"""Enhanced micro:bit program for Task 2 face recognition.

This version keeps the behaviour required by the physical Tiny:bit Pro
demonstration while making the serial handling easier to verify:

* The two supplied K210 enrolment slots map 0 -> 1 and 1 -> 2.
* A no-match frame or any other face slot displays a question mark, matching
  the live demonstration in which only the two registered faces show 1 or 2.
* Malformed or unrelated data is ignored without changing the display.
* An optional trailing comma is accepted because the supplied K210 program
  transmits frames such as ``$08Y00,#``.
* USB terminal events are emitted only for mapped, recognised faces and are
  deduplicated while the same result remains on screen.
"""

from microbit import display, pin1, pin2, running_time, sleep, uart


UART_BAUDRATE = 115200
MAX_BODY_BYTES = 6
FACE_CLASS = b"08"
UNKNOWN_SYMBOL = "?"
DISPLAY_TIMEOUT_MS = 2000
TERMINAL_SETTLE_MS = 200

# Single source of truth for the two slots supported by the supplied K210
# program (ENROLLMENT_LIMIT = 2). Any other recognised slot is not mapped.
FACE_NUMBERS = {
    0: "1",
    1: "2",
}


def use_k210_uart():
    """Route the shared UART peripheral to the K210 link on P1/P2."""
    uart.init(baudrate=UART_BAUDRATE, tx=pin1, rx=pin2)


def use_usb_console():
    """Temporarily route the shared UART peripheral to the USB console."""
    uart.init(baudrate=UART_BAUDRATE)


def announce_ready():
    """Tell the host monitor that the micro:bit has started."""
    print("SYSTEM,READY")
    sleep(TERMINAL_SETTLE_MS)


def send_terminal_event(slot):
    """Forward one mapped face slot to the Python monitor, then restore RX."""
    use_usb_console()
    sleep(40)
    print("FACE,{}".format(slot))
    sleep(TERMINAL_SETTLE_MS)
    use_k210_uart()


def parse_face_body(body):
    """Classify a frame body.

    Returns ``(symbol, slot)`` where ``slot`` is ``None`` for an unknown
    result. Returns ``None`` for malformed or unrelated data.
    """
    if body.endswith(b","):
        body = body[:-1]

    if len(body) == 3 and body[:2] == FACE_CLASS and body[2] == ord("N"):
        return UNKNOWN_SYMBOL, None

    if (
        len(body) != 5
        or body[:2] != FACE_CLASS
        or body[2] != ord("Y")
    ):
        return None

    high = body[3]
    low = body[4]
    if not (ord("0") <= high <= ord("9")):
        return None
    if not (ord("0") <= low <= ord("9")):
        return None

    slot = (high - ord("0")) * 10 + (low - ord("0"))
    symbol = FACE_NUMBERS.get(slot)
    if symbol is None:
        return UNKNOWN_SYMBOL, None
    return symbol, slot


class FrameAssembler:
    """Incrementally recover ``$...`` frames from an unreliable byte stream."""

    def __init__(self):
        self._body = None
        self._overflow = False

    def _reset(self):
        self._body = None
        self._overflow = False

    def feed(self, value):
        """Consume one byte and return a completed body, or ``None``."""
        if value == ord("$"):
            self._body = bytearray()
            self._overflow = False
            return None

        if self._body is None:
            return None

        if value == ord("#"):
            completed = None
            if not self._overflow:
                completed = bytes(self._body)
            self._reset()
            return completed

        if len(self._body) >= MAX_BODY_BYTES:
            self._overflow = True
        else:
            self._body.append(value)
        return None


def main():
    display.clear()
    assembler = FrameAssembler()
    shown_symbol = None
    shown_at = running_time()

    # USB console is still selected after reset, so boot status goes out first.
    announce_ready()
    use_k210_uart()

    while True:
        incoming = uart.read()
        if incoming:
            for value in incoming:
                body = assembler.feed(value)
                if body is None:
                    continue
                result = parse_face_body(body)
                if result is None:
                    continue

                symbol, slot = result
                shown_at = running_time()
                if symbol == shown_symbol:
                    continue

                display.show(symbol)
                shown_symbol = symbol
                if slot is not None:
                    send_terminal_event(slot)

        if (
            shown_symbol is not None
            and running_time() - shown_at >= DISPLAY_TIMEOUT_MS
        ):
            display.clear()
            shown_symbol = None

        sleep(10)


if __name__ == "__main__":
    main()
