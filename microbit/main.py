"""micro:bit face-recognition LED demo.

Flash this file with Mu Editor in BBC micro:bit mode.

K210 serial configuration:
    micro:bit P1 -> TX
    micro:bit P2 -> RX
    baud rate    -> 115200
"""

from microbit import display, Image, pin1, pin2, sleep, uart


FACE_CLASS = "08"
FACE_UNKNOWN = -1
PACKET_INVALID = -2
UART_BAUDRATE = 115200
MAX_BUFFER_SIZE = 128

# The face IDs registered by the K210 are mapped to the numbers shown
# on the micro:bit LED matrix.
FACE_TO_NUMBER = {
    0: "1",
    1: "2",
    2: "3",
}


def face_id_from_packet(packet):
    """Return a face ID, -1 for no match, or -2 for malformed data."""
    if not packet or not packet.startswith("$") or not packet.endswith("#"):
        return PACKET_INVALID

    body = packet[1:-1]
    if len(body) < 3 or body[0:2] != FACE_CLASS:
        return PACKET_INVALID

    status = body[2]
    if status == "N":
        return FACE_UNKNOWN
    if status != "Y" or len(body) != 5:
        return PACKET_INVALID

    face_id_text = body[3:5]
    if not (
        "0" <= face_id_text[0] <= "9"
        and "0" <= face_id_text[1] <= "9"
    ):
        return PACKET_INVALID

    return int(face_id_text)


def use_k210_uart():
    """Route the shared UART hardware to the K210 serial pins."""
    uart.init(
        baudrate=UART_BAUDRATE,
        bits=8,
        parity=None,
        stop=1,
        tx=pin1,
        rx=pin2,
    )


def use_usb_console():
    """Route the shared UART hardware back to the USB console."""
    uart.init(baudrate=UART_BAUDRATE)


def extract_frames(rx_buffer):
    """Extract complete frames and return them with the remaining buffer."""
    frames = []

    while "#" in rx_buffer:
        chunk, rx_buffer = rx_buffer.split("#", 1)
        start = chunk.rfind("$")
        if start >= 0:
            frames.append(chunk[start:] + "#")

    return frames, rx_buffer


def handle_face(face_id):
    """Update the LED and report significant events over USB serial."""
    global last_event

    if face_id >= 0:
        number = FACE_TO_NUMBER.get(face_id)
        if number is None:
            display.show("?")
            last_event = ("unmapped", face_id)
            return
        display.show(number)
        event = ("recognised", face_id)
    elif face_id == FACE_UNKNOWN:
        display.show("?")
        last_event = ("unknown", face_id)
        return
    else:
        # Do not let one malformed packet hide a valid face result.
        last_event = ("invalid", face_id)
        return

    if event != last_event:
        # The micro:bit shares one UART between external pins and the USB
        # console. Restore the console briefly so the PC can read the event.
        use_usb_console()
        sleep(200)
        print("FACE,{}".format(face_id))
        sleep(300)
        use_k210_uart()
        last_event = event


rx_buffer = ""
last_event = None
display.show(Image.HAPPY)
print("SYSTEM,READY")
sleep(4000)
use_k210_uart()

while True:
    incoming = uart.read()

    if incoming:
        try:
            rx_buffer += incoming.decode("utf-8")
        except UnicodeError:
            rx_buffer = ""

        if len(rx_buffer) > MAX_BUFFER_SIZE:
            # Retain only the newest data so the loop cannot grow forever.
            rx_buffer = rx_buffer[-MAX_BUFFER_SIZE:]

        frames, rx_buffer = extract_frames(rx_buffer)
        for frame in frames:
            handle_face(face_id_from_packet(frame))

    sleep(10)

