# Developer Implementation Evidence

## Document Control

| Field | Value |
| --- | --- |
| Project | Project Robot2: Using Agile with micro:bit Robot - Face Recognition |
| Repository owner | WuLei (GitHub: ShawnLay44) |
| Delivery mode | Single-student completion |
| Evidence date | 17 December 2026 |
| Implementation status | Tasks 1-3 implemented and demonstrated |
| Automated tests | 24 passed |
| Demonstration | <https://www.bilibili.com/video/BV1zYUKzREPN/> |

This document records the software and evidence retained in the repository.
Supplied courseware is identified separately from the enhanced Task 2
implementation and the earlier desktop prototype.

## Demonstrated Behaviour

| Task | Behaviour | Source |
| --- | --- | --- |
| Task 1 | Starts at `1`; button A cycles `1 -> 2 -> 3 -> 1` | `tasks/task1_led_display.py` (supplied code, unchanged) |
| Task 2 | Registered slot 0 shows `1`; registered slot 1 shows `2`; unregistered faces or any other slot show `?` | `tasks/task2_face_recognition.py` (enhanced) |
| Task 2 terminal | Only mapped faces emit `FACE,0` or `FACE,1` on USB; `?` emits no mapped event | `tasks/task2_face_recognition.py` |
| Task 3 | On a matched face, K1 computes SHA-256 of the current face feature; LCD shows the prefix and K210 console can show the full digest | `third_party/courseware/k210/main.py` |
| Task 3 PC check | Hashes fixed sample bytes and prints deterministic-comparison booleans | `third_party/courseware/task3_pc_face_hash.py` |

The supplied K210 program sets `ENROLLMENT_LIMIT = 2`. The final Task 2
program therefore maps only slots 0 and 1 to digits 1 and 2. A non-match or
any other slot displays `?`; the mapping is not a claim that a third
enrolment exists in the supplied firmware.

## System and Data Flow

```text
Tiny:bit Pro K210 camera
    |
    | face recognition, UART 115200 baud
    v
Enhanced micro:bit Task 2
    |
    +--> LED: slot 0 -> 1, slot 1 -> 2, otherwise ?
    |
    +--> brief USB console event: FACE,0 or FACE,1
              |
              v
    Earlier desktop prototype: mapping + keyed HMAC-SHA-256

K210 matched face + K1
    |
    +--> SHA-256 of extracted face feature
              |
              +--> LCD prefix
              +--> full digest on K210 console
```

The K210 feature-hash demonstration and the desktop keyed-hash prototype
are distinct. Plain SHA-256 on the K210 is not encryption or anonymisation.
The desktop HMAC prototype uses `FACE_HASH_SECRET` and does not represent
the algorithm running inside the supplied K210 program.

## Enhanced Task 2 Design

`tasks/task2_face_recognition.py` preserves the demonstrated behaviour while
adding structure and validation:

1. `FACE_NUMBERS` is the single explicit mapping: `{0: "1", 1: "2"}`.
2. `FrameAssembler` resynchronises on `$`, discards oversized frames and
   recovers after noise or an incomplete frame.
3. The supplied K210 output contains a comma before `#`, for example
   `$08Y00,#`. One optional trailing comma is accepted explicitly.
4. A valid `08Y` frame must contain exactly two decimal digits. Slot 0 maps
   to `1`, slot 1 maps to `2`, and every other slot maps to `?`.
5. A valid no-match such as `$08N,#` maps to `?`.
6. Malformed or unrelated frames are ignored without changing the display.
7. Repeated identical results do not repeatedly emit terminal events.
8. A result remains visible for two seconds and then clears.
9. `SYSTEM,READY` is sent at startup before routing the UART to the K210.

### Observed Packet Compatibility

| Input | Meaning | Enhanced result |
| --- | --- | --- |
| `$08Y00,#` | Registered face in slot 0 | LED `1`, terminal `FACE,0` |
| `$08Y01,#` | Registered face in slot 1 | LED `2`, terminal `FACE,1` |
| `$08Y02,#` | Recognised slot outside final map | LED `?`, no mapped event |
| `$08N,#` | No registered face matched | LED `?`, no mapped event |
| `$09Y00,#` | Wrong class | Ignored |
| Noise or incomplete frame | Malformed input | Ignored |

## Source File Responsibilities

| Path | Responsibility |
| --- | --- |
| `tasks/task1_led_display.py` | Unchanged supplied Task 1 LED cycle |
| `tasks/task2_face_recognition.py` | Enhanced Task 2 micro:bit implementation |
| `third_party/courseware/k210/main.py` | Shared supplied Task 2/3 camera, two-slot enrolment and Task 3 feature hashing |
| `third_party/courseware/task3_pc_face_hash.py` | Supplied optional fixed-byte SHA-256 PC check |
| `microbit/main.py` | Earlier prototype micro:bit implementation |
| `host/k210_protocol.py` | Prototype frame parsing and buffered stream extraction |
| `host/privacy.py` | Prototype keyed HMAC-SHA-256 and input validation |
| `host/face_session.py` | Prototype mapping, unknown handling and digest orchestration |
| `host/serial_monitor.py` | Prototype PC monitor for `FACE,<slot>` events |
| `tests/test_task2_face_recognition.py` | Ten enhanced Task 2 tests using a desktop micro:bit stub |
| `tests/test_*.py` (other files) | Fourteen prototype tests |
| `docs/evidence/git-history/` | Six supplied single-author GitHub and terminal evidence captures |

## Automated Test Results

Command:

```powershell
python -B -m unittest discover -s tests -v
```

Result on 15 December 2026:

```text
Ran 24 tests in 0.003s

OK
```

| Area | Coverage | Result |
| --- | --- | --- |
| Enhanced Task 2 mapping and parsing | Explicit two-slot map; trailing comma; `?`; unmapped slot; malformed bodies | Pass |
| Enhanced Task 2 framing | Multiple frames and noise; nested `$` recovery; oversized frame; stray terminator | Pass |
| Prototype K210 protocol | Registered IDs, unknown, malformed and buffered frames | Pass |
| Prototype privacy and session | Determinism, key sensitivity, invalid input, mapping and unknown exclusion | Pass |
| Serial-port discovery | USB identity matching and missing-device handling | Pass |
| **Total** | **24 tests** | **24 Pass** |

## Hardware and Demo Evidence

| Item | Status | Evidence |
| --- | --- | --- |
| Task 1 LED sequence | Demonstrated | Recorded Project 5 video |
| Task 2 registered faces show 1 and 2 | Demonstrated | Recorded Project 5 video and supplied firmware limits |
| Task 2 unregistered face shows `?` | Demonstrated and tested | Recorded video and automated tests |
| Task 3 SHA-256 output | Demonstrated on the K210 camera module screen | Recorded Project 5 video; full digest is also available on the K210 console |
| Single-author Git history | Captured | Six screenshots under `docs/evidence/git-history/` |
| Carrier-board version close-up | Not separately stored | Use the recorded demonstration as primary evidence |
| Power-cycle board-version test record | Not separately documented | Avoid claiming a separate controlled test |

The final demonstration is available at:

<https://www.bilibili.com/video/BV1zYUKzREPN/>

## Remaining Release Work

1. Hand the final package to the class representative and keep the delivery
   confirmation before 20 December 2026.
2. Keep the public CV, wider portfolio, project repository and Bilibili
   video available during assessment.
3. Mark US-20 Done after the class representative confirms receipt.

The three verified LED photos are stored under `docs/evidence/led-numbers/`
and included in the final merged presentation and package.
