from microbit import display, pin1, pin2, running_time, sleep, uart


DIGITS = "123"
DISPLAY_TIMEOUT_MS = 2000


def use_k210_uart():
    uart.init(baudrate=115200, tx=pin1, rx=pin2)


def send_terminal_event(face_id):
    """Send a recognised face event over USB, then resume K210 UART input."""
    uart.init(baudrate=115200)
    sleep(40)
    print("FACE,{}".format(face_id))
    sleep(200)
    use_k210_uart()


def face_symbol(packet):
    if len(packet) < 3 or packet[:2] != b"08":
        return None
    if packet[2] != ord("Y"):
        return "?"

    slot_digits = bytearray()
    for value in packet[3:5]:
        if not ord("0") <= value <= ord("9"):
            break
        slot_digits.append(value)
    if not slot_digits:
        return None
    slot = int(bytes(slot_digits))
    if slot >= len(DIGITS):
        return "?"
    return DIGITS[slot]


def recognised_slot(packet):
    """Return the zero-based face slot for a valid Y packet, otherwise None."""
    if len(packet) < 5 or packet[:2] != b"08" or packet[2] != ord("Y"):
        return None
    if not (ord("0") <= packet[3] <= ord("9")):
        return None
    if not (ord("0") <= packet[4] <= ord("9")):
        return None
    slot = int(bytes(packet[3:5]))
    if slot >= len(DIGITS):
        return None
    return slot


def main():
    use_k210_uart()
    display.clear()
    packet = None
    shown = None
    received_at = running_time()

    while True:
        message = uart.read()
        if message:
            for value in message:
                if value == ord("$"):
                    packet = bytearray()
                elif packet is not None:
                    if value == ord("#"):
                        symbol = face_symbol(packet)
                        slot = recognised_slot(packet)
                        packet = None
                        if symbol is not None:
                            received_at = running_time()
                            if symbol != shown:
                                display.show(symbol)
                                shown = symbol
                                if slot is not None:
                                    send_terminal_event(slot)
                    elif len(packet) < 5:
                        packet.append(value)

        if shown is not None and running_time() - received_at >= DISPLAY_TIMEOUT_MS:
            display.clear()
            shown = None
        sleep(10)


if __name__ == "__main__":
    main()
