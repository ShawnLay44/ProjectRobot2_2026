# Developer Implementation Evidence

## Document Control

| Field | Value |
| --- | --- |
| Project | Project Robot2: Using Agile with micro:bit Robot - Face Recognition |
| Repository owner | ShawnLay44 |
| Branch | `developer` |
| Evidence date | 13 December 2026 |
| Software status | Desktop pipeline implemented and tested |
| Hardware status | Partially observed: K210 camera active and unknown face displays `?`; full three-face verification pending |

This document records software that has actually been implemented and
tested. Hardware-dependent acceptance criteria remain open until the
micro:bit, K210 camera module and shared robot are available.

## Implementation Objective

The implemented software provides three functions:

1. Receive and validate a face-recognition packet from the K210 vision
   module.
2. Map recognised face IDs 0, 1 and 2 to the LED values 1, 2 and 3.
3. Generate a keyed SHA-256 digest for each recognised and mapped face
   without storing a raw face image.

The desktop simulation and automated tests allow development and
verification before hardware integration.

## System Architecture

```text
K210 camera and face-recognition model
                |
                | UART, 115200 baud
                | K210 TX -> micro:bit P2
                | K210 RX <- micro:bit P1
                v
micro:bit MicroPython program
                |
                +--> 5x5 LED matrix number
                |
                +--> USB serial event to desktop monitor
                              |
                              v
                 Python face session and hashing
                              |
                              +--> configured number
                              +--> keyed SHA-256 digest
```

The K210 performs face recognition. The micro:bit does not run the face
recognition model itself.

## Source File Responsibilities

| File | Responsibility | Current status |
| --- | --- | --- |
| `microbit/main.py` | Initialise UART, parse K210 packets, update the LED matrix and report face events over USB serial | Implemented; hardware test pending |
| `host/k210_protocol.py` | Parse the K210 face-recognition protocol and extract complete frames from buffered serial text | Implemented and tested |
| `host/privacy.py` | Generate keyed SHA-256 digests and validate face IDs and secrets | Implemented and tested |
| `host/face_session.py` | Coordinate face-ID mapping, unknown handling and digest generation | Implemented and tested |
| `host/simulate.py` | Run representative packets without hardware | Implemented and tested |
| `host/serial_monitor.py` | Read face events from the micro:bit USB serial port and display the mapped value and digest | Implemented; hardware test pending |
| `tests/test_k210_protocol.py` | Test valid, unknown, malformed and buffered K210 packets | Passing |
| `tests/test_privacy.py` | Test deterministic hashing, key sensitivity and input validation | Passing |
| `tests/test_face_session.py` | Test face-to-number mapping and unknown or invalid handling | Passing |
| `tests/test_serial_monitor.py` | Test automatic micro:bit USB serial-port discovery | Passing |

## K210 Serial Protocol

The official Yahboom K210 MakeCode extension uses a frame beginning with
`$`, ending with `#`, and containing a two-digit class code.

The face-recognition frame format is:

```text
$08Yxx#
```

| Position | Meaning |
| --- | --- |
| `$` | Frame start |
| `08` | Face-recognition result |
| `Y` | A registered face was recognised |
| `N` | No registered face matched |
| `xx` | Two-digit face ID from 00 to 99 |
| `#` | Frame end |

The official extension maps a correct `$08N...#` packet to `-1`. It maps
a frame with the wrong class or malformed structure to `-2`.

### Parser Behaviour

- `$08Y00#` returns face ID `0`.
- `$08Y01#` returns face ID `1`.
- `$08Y02#` returns face ID `2`.
- `$08N#` and `$08N00#` return the unknown-face value `-1`.
- A malformed or unrelated packet returns `-2`.
- Incomplete data remains in the receive buffer until the `#` terminator
  arrives.
- Text before the most recent `$` is discarded as serial noise.

## Face-to-Number Mapping

The configured mapping is stored in one source location:

```python
FACE_TO_NUMBER = {
    0: "1",
    1: "2",
    2: "3",
}
```

| K210 face ID | LED display | System meaning |
| ---: | --- | --- |
| 0 | 1 | First enrolled person or approved test record |
| 1 | 2 | Second enrolled person or approved test record |
| 2 | 3 | Third enrolled person or approved test record |
| Other recognised ID | `?` | Unmapped face |
| `-1` | `?` | No registered face matched |
| `-2` | No LED change | Malformed packet or invalid data |

The micro:bit and desktop monitor use `?` for an unknown face. The
desktop monitor uses `!` for invalid data.

## Data Protection Implementation

The hashing function uses HMAC-SHA-256:

```python
hmac.new(
    secret_key,
    "face-id:{:02d}".format(face_id).encode("ascii"),
    hashlib.sha256,
).hexdigest()
```

The output is a 64-character hexadecimal digest.

### Security Properties Demonstrated

- The same face ID and secret produce the same digest.
- Different face IDs produce different digests.
- Changing the secret produces a different digest.
- Unknown, unmapped and malformed records do not produce digests.
- The secret is read from the `FACE_HASH_SECRET` environment variable.
- The source repository does not contain the runtime secret.
- Raw face photographs are not stored by the software.

### Limitation

The K210 protocol exposes a small numeric face ID rather than the full
biometric template. Hashing this ID demonstrates keyed data protection,
but it does not anonymise a face template. A production system would
need template encryption, controlled key management, consent handling,
retention limits and deletion controls.

## Automated Test Results

### Test Command

```powershell
cd "C:\Users\Public\Documents\Project5"
python -B -m unittest discover -s tests -v
```

### Observed Result

```text
Ran 14 tests in 0.001s
OK
```

### Test Coverage

| Test | Input or condition | Expected result | Status |
| --- | --- | --- | --- |
| Registered face 0 | `$08Y00#` | Face ID 0 | Pass |
| Registered face 1 | `$08Y01#` | Face ID 1 | Pass |
| Registered face 2 | `$08Y02#` | Face ID 2 | Pass |
| Unknown face | `$08N#` | `-1` and no digest | Pass |
| Unknown face with ID | `$08N00#` | `-1` and no digest | Pass |
| Short frame | `$08Y0#` | Invalid result | Pass |
| Non-numeric face ID | `$08YAB#` | Invalid result | Pass |
| Wrong class | `$09Y00#` | Invalid result | Pass |
| Unexpected status | `$08X00#` | Invalid result | Pass |
| Multiple buffered frames | Noise plus two complete frames | Both frames extracted in order | Pass |
| Deterministic hash | Same face and secret twice | Identical 64-character digest | Pass |
| Key sensitivity | Same face with two secrets | Different digests | Pass |
| Input validation | Empty secret and invalid face ID | Appropriate exception | Pass |
| End-to-end session mapping | Face IDs 0, 1 and 2 | Displays 1, 2 and 3 | Pass |
| micro:bit auto-detection | Matching and non-matching USB VID/PID devices | Finds the micro:bit port and ignores other devices | Pass |

## Desktop Simulation Evidence

### Test Command

```powershell
$env:FACE_HASH_SECRET = "developer-evidence-secret"
python -B -m host.simulate
```

### Observed Output

```text
packet        face_id  display  status      digest
----------------------------------------------------------------------------------------
$08Y00#       0        1        recognised  ddab96d9e54fe90ae0786044e0bdfc1f0d41626207cf6299a640e3ae46c25d60
$08Y01#       1        2        recognised  7bb0c23fe93a65d8dd30f7c7ee46108c4a7c0c1de325619201271f650acff50b
$08Y02#       2        3        recognised  228f034c2616648fbee5b3bdc714a75613d849e3c506cf9084eb6ae5d43d51df
$08N#         -1       ?        unknown     -
$08Y99#       99       ?        unmapped    -
$09Y00#       -2       !        invalid     -
noise         -2       !        invalid     -
```

The digest values are deterministic for the documented demonstration
secret and are not secret production credentials.

## Hardware Verification Still Required

The following items must not be marked complete until tested on the
physical robot:

| Verification | Required evidence | Status |
| --- | --- | --- |
| Confirm bottom switch is set to TXD1 rather than MIC | Photograph of the switch position | Pending |
| Confirm carrier-board version | Labeled photograph of V1 or V2 board | To Do |
| Confirm P1/P2 UART wiring | Photograph and packet capture | To Do |
| Verify 115200 baud communication | Received `$08Yxx#` packet | To Do |
| Display 1, 2 and 3 on the LED matrix | Photo or continuous video | To Do |
| Enrol three consenting faces with K1 | Enrolment footage | To Do |
| Recognise all three faces | Live demonstration | To Do |
| Run digest output continuously | Desktop screen recording | To Do |
| Recover after K210 or battery restart | Restart test note | To Do |

## Technical Report Evidence Checklist

Capture and retain the following evidence when hardware becomes
available:

1. Wide photograph of the car before power is applied.
2. Close photograph of the micro:bit and carrier board.
3. Clear photograph of K210 TX/RX wiring.
4. Photograph showing V1 or V2 board marking.
5. Screenshot or terminal capture of one valid K210 packet.
6. LED matrix photographs for face IDs 0, 1 and 2.
7. K210 camera screen after each face is enrolled.
8. Desktop monitor showing face ID, display value and digest.
9. Unknown-face result.
10. Power-cycle recovery result.
11. Test-matrix completion record.
12. Git history showing commits on all role branches.

## Reproduction Commands

Syntax and test verification:

```powershell
python -m py_compile microbit/main.py
python -m unittest discover -s tests -v
```

Simulation:

```powershell
$env:FACE_HASH_SECRET = "replace-with-a-private-course-secret"
python -m host.simulate
```

Desktop serial monitor after hardware integration:

```powershell
python -m pip install -r requirements.txt
$env:FACE_HASH_SECRET = "replace-with-a-private-course-secret"
python -m host.serial_monitor --port COM3
```

## Current Implementation Status

| Work item | Status | Evidence |
| --- | --- | --- |
| Software architecture | Complete | Source modules and README |
| K210 parser | Complete | Protocol tests |
| Face-to-number mapping | Complete in software | Session tests and simulator |
| Keyed face-record hashing | Complete in software | Privacy tests and simulator |
| Unknown and malformed handling | Complete in software | Parser and session tests |
| Hardware UART verification | Pending | Requires physical robot |
| Three-face recognition | Pending | Requires controlled test participants |
| Final evidence pack | In Progress | Evidence checklist above |

