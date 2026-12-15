# Project 5 Task Code

This folder separates the submitted Task 1 and Task 2 programs from the
earlier desktop prototype in `microbit/`, `host/` and `tests/`.

## Task 1: LED number display

File: `tasks/task1_led_display.py`

The program starts at `1`. Each press of button A advances the display
`1 -> 2 -> 3 -> 1`. This is the course-provided Task 1 source used for the
demonstration and is kept byte-for-byte unchanged. It is not presented as
original work.

## Task 2: Face recognition and mapped LED output

File: `tasks/task2_face_recognition.py`

This is the enhanced submission version of the micro:bit program. It keeps
the required K210 UART, LED output, unknown-face `?`, two-second timeout and
USB terminal event behaviour, while improving structure and validation:

- the two demonstrated enrolment slots map explicitly as `0 -> 1` and
  `1 -> 2` in one dictionary;
- a small `FrameAssembler` state machine resynchronises on `$`, rejects
  oversized frames and recovers cleanly after noise or a partial frame;
- packet validation checks class, status, exact length and two decimal digits;
- the trailing comma emitted by the supplied K210 program (`$08Y00,#`) is
  accepted explicitly;
- malformed or unrelated frames are ignored without disturbing the current
  LED result;
- terminal events are emitted only for mapped faces and are deduplicated;
- the startup event `SYSTEM,READY` is sent before the shared UART is routed
  to the K210 pins.

The normal desktop serial monitor remains compatible:

```powershell
python -m host.serial_monitor
```

The unit tests load this file with a minimal desktop `microbit` stub:

```powershell
python -B -m unittest discover -s tests -v
```

### Supplied K210 firmware

The camera-side program is in `third_party/courseware/k210/main.py`. It is
the unmodified courseware version based on Yahboom's Tiny:bit Pro example.
Tasks 2 and 3 use the same K210 program. It requires the original KPU model
files on the TF card and is retained under `third_party/` so attribution is
clear. The enhanced work submitted as Task 2 is the micro:bit program above.

The supplied firmware has `ENROLLMENT_LIMIT = 2`, so a live run enrols two
people and uses slots `0` and `1`. The final Task 2 program therefore maps
exactly those slots to LED values `1` and `2`. A non-match, an unregistered
face or any other face slot displays `?`, matching the recorded hardware
demonstration. No `FACE` terminal event is emitted for `?`.

## Task 3: SHA-256 demonstration

The K210 side reuses `third_party/courseware/k210/main.py`. After two faces
are enrolled, press K1 while a matched face is in the green box. The K210
hashes the extracted face feature; the LCD shows the first 16 hexadecimal
characters and the K210 console prints the full digest.

The supplied optional PC consistency check is retained unchanged at
`third_party/courseware/task3_pc_face_hash.py`. It hashes fixed sample bytes
rather than live camera data and prints two `True` comparisons.

The repository's original keyed `HMAC-SHA-256` desktop prototype remains in
`host/privacy.py`. It is a separate demonstration of protected event records
and is not claimed to be the algorithm running inside the supplied K210
program.
