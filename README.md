# ProjectRobot2_2026

Completed single-student submission repository for Project Robot 2 and the
Project 5 Tiny:bit Pro tasks.

**Demonstration video:** <https://www.bilibili.com/video/BV1zYUKzREPN/>

## Project 5 deliverables

| Area | Location |
| --- | --- |
| Final sprint plan, reviews and retrospectives | [`agile/sprint_plan.md`](agile/sprint_plan.md) |
| Updated Product Backlog | [`agile/product_backlog.md`](agile/product_backlog.md) |
| Editable burndown chart (17 December actual) | [`agile/burndown_chart.xlsx`](agile/burndown_chart.xlsx) |
| Task 1 LED program | [`tasks/task1_led_display.py`](tasks/task1_led_display.py) |
| Enhanced Task 2 micro:bit program | [`tasks/task2_face_recognition.py`](tasks/task2_face_recognition.py) |
| Shared supplied K210 firmware and Task 3 PC check | [`third_party/courseware/`](third_party/courseware/) |
| Task notes and attribution | [`tasks/README.md`](tasks/README.md) |
| Git evidence screenshots | [`docs/evidence/git-history/`](docs/evidence/git-history/) |
| LED display photos for 1, 2 and 3 | [`docs/evidence/led-numbers/`](docs/evidence/led-numbers/) |
| Hardware and K210 overview photos | [`docs/evidence/hardware/`](docs/evidence/hardware/) |
| Registered and unregistered face results | [`docs/evidence/face-recognition/`](docs/evidence/face-recognition/) |
| Rendered burndown chart | [`docs/evidence/agile/burndown_chart.png`](docs/evidence/agile/burndown_chart.png) |
| Final Technical Report, Socio-Technical Analysis and Career Development Plan (DOCX and PDF) | [`reports/`](reports/) |
| Final merged presentation (PPTX and PDF) | [`reports/Project_Robot2_Final_Presentation.pptx`](reports/Project_Robot2_Final_Presentation.pptx) |

The enhanced Task 2 program is based on the behaviour observed during the
hardware demonstration, but it is a new structured implementation. It uses
an explicit mapping table, a resynchronising frame assembler, strict field
validation, optional trailing-comma handling, deduplicated terminal events
and a startup notification. The supplied K210 firmware is kept separately
under `third_party/courseware/` with attribution.

## Earlier desktop prototype

The repository also retains the original software prototype for the
Tiny:bit Pro face-recognition project.

The Project 5 demonstration has three functional parts:

1. Display a number on the micro:bit LED matrix.
2. Receive a face-recognition result from the K210 camera module.
3. Produce SHA-256 output from the extracted K210 face feature. The earlier
   desktop prototype separately demonstrates keyed HMAC-SHA-256 records.

The micro:bit program receives K210 packets over UART pins P1/P2 at
115200 baud. The desktop tools can be tested without any hardware.

On the micro:bit, the external P1/P2 UART and the USB Python console share
the same hardware. The firmware briefly switches back to USB to emit
`SYSTEM,READY` and `FACE,<id>` events, then returns to P1/P2 for K210 data.
Start the serial monitor before pressing the micro:bit reset button.

## Recommended editors

- Use Mu Editor in `BBC micro:bit` mode to edit and flash the code in
  `microbit/main.py`.
- Use VS Code or another Python editor for the files in `host/` and
  `tests/`.

## Desktop test without hardware

From this directory:

```powershell
python -m unittest discover -s tests -v
python -m host.simulate
```

The suite currently contains 24 tests: the 14 original prototype tests and
10 tests for the enhanced Task 2 micro:bit implementation.

Set a private demonstration secret before running the simulator:

```powershell
$env:FACE_HASH_SECRET = "replace-with-a-private-course-secret"
python -m host.simulate
```

If `FACE_HASH_SECRET` is not set, the simulator uses a clearly marked
development-only key. Do not use that key for real biometric data.

## K210 packet format

The official Yahboom K210 extension expects packets such as:

```text
$08Y00#
$08Y01#
$08N#
```

- `$` starts a packet and `#` ends it.
- `08` identifies face recognition.
- `Y` means a registered face was recognised.
- `N` means no registered face matched.
- `00`, `01`, and `02` are two-digit face IDs.
- A malformed packet is mapped to `-2`.

The default mapping is:

| K210 face ID | micro:bit LED |
| --- | --- |
| 0 | 1 |
| 1 | 2 |
| 2 | 3 |
| -1 | `?` |
| any other ID | `?` |

## Flash the micro:bit program

1. Connect the micro:bit directly with a micro-USB data cable.
2. Open Mu Editor and select `BBC micro:bit` mode.
3. Load `microbit/main.py`.
4. Click `Check`, then `Flash`.
5. Reconnect the micro:bit to the car.
6. Make sure the K210 TF card has the face-recognition program selected
   as `main` and the camera displays its live view.

This version only handles LED output and K210 communication, so the
Tiny:bit MicroPython motor library is not required. If motor-control
code is added later, install the Tiny:bit MicroPython library first.
Flashing a MakeCode `.hex` file can replace the MicroPython environment,
so do not mix MakeCode and MicroPython firmware during the demonstration.

## Run the desktop serial monitor

Install the optional dependency:

```powershell
python -m pip install -r requirements.txt
```

Run the monitor using the micro:bit USB serial port:

```powershell
$env:FACE_HASH_SECRET = "replace-with-a-private-course-secret"
python -m host.serial_monitor
```

The monitor automatically finds the micro:bit USB serial port. If more
than one serial device is connected, select the port explicitly with
`--port COM9`.

If no parsed face events appear, inspect the raw serial output:

```powershell
python -m host.serial_probe
```

The micro:bit program prints `SYSTEM,READY` after startup and
`FACE,<id>` when the recognition state changes.

## Terminal-enabled Task 2 versions

`tasks/task2_face_recognition.py` is the final enhanced Task 2 version used
for this submission. It preserves the working LED and terminal behaviour
while adding the protocol and structure improvements listed in
[`tasks/README.md`](tasks/README.md).

`microbit/microbit_k210_terminal.py` is the earlier terminal-ready variant
from the hardware investigation. It remains in Git history as an
intermediate implementation, but it is not the final Task 2 submission
file.

Start the monitor first:

```powershell
$env:FACE_HASH_SECRET = "replace-with-a-private-course-secret"
python -m host.serial_monitor
```

When registered slot 0 or slot 1 is recognised, the LED shows `1` or `2`
for two seconds, and the monitor prints the face ID, display value and
digest. An unregistered face or any other slot shows `?` and does not
create a digest or mapped `FACE` terminal event.

## Hardware verification checklist

- Confirm whether the car uses a V1 or V2 micro:bit carrier board.
- Set the bottom slide switch to the `TXD1` side, not `MIC`.
  `TXD1` connects serial TX to P1; `MIC` selects the sound sensor
  that shares P1.
- Confirm K210 UART TX/RX are connected to micro:bit P2/P1 respectively.
- Confirm both sides use 115200 baud.
- Register the supported faces by pressing K1 for each new face. The
  supplied K210 program allows two active enrolments. The final enhanced
  Task 2 program maps exactly `0 -> 1` and `1 -> 2`; all other results show
  `?`.
- Show each enrolled face to verify the LED mapping.
- Disconnect the K210 before testing malformed packets in the simulator.
- Verify that the digest changes when the secret key changes.

The serial pin mapping and packet structure come from the official
Yahboom `K210-Module` MakeCode extension. The hardware must still be
tested on the actual car because carrier-board versions may differ.

