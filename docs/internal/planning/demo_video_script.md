# Five-Minute Demonstration Video Script

## Production Notes

- Target duration: 5 minutes
- Spoken language: English
- Visual language: English except the approved school logo
- Capture the actual run on the project hardware
- Keep the physical car, K210 display and Python monitor visible
- Replace bracketed screen cues with the final evidence

## 0:00-0:25 Opening

**Visual**

Wide shot of the Tiny:bit Pro car and laptop. The camera should be powered
but no face should yet be recognised.

**Narration**

Hello. This is Project Robot2, a micro:bit and K210 face-recognition
robot. The project recognises up to three enrolled faces, displays a
configured number on the LED matrix, and demonstrates protected handling
of the recognition result in a Python program.

## 0:25-1:05 Purpose and Design

**Visual**

Show the system architecture slide:

```text
K210 camera -> micro:bit display -> Python monitor and digest
```

**Narration**

The K210 camera performs face recognition. It sends a short UART message
to the micro:bit at 115200 baud. The micro:bit parses the message,
selects the matching LED value, and forwards the face event to a Python
monitor on the laptop. The Python program creates a keyed SHA-256 digest
for each accepted mapped face.

## 1:05-1:40 Hardware Setup

**Visual**

Close shots of the car, the carrier board, the K210 camera and the P1/P2
connection. Show the powered camera display.

**Narration**

The robot uses the Tiny:bit Pro platform. The K210 camera is connected to
the micro:bit serial pins, with P1 used for transmit and P2 for receive.
The camera starts in face-recognition mode and shows its live view before
the test begins.

## 1:40-2:20 LED Number Demonstration

**Visual**

Show the LED matrix while introducing face ID 0, then ID 1, then ID 2.

**Narration**

Face ID zero maps to number one. Face ID one maps to number two. Face ID
two maps to number three. This keeps the mapping explicit and prevents an
unknown face from being shown as one of the approved results.

## 2:20-3:05 Face Enrolment and Recognition

**Visual**

Show the camera display and each consenting test face in turn. Press K1
only for the face currently being enrolled. Show the recognised score and
the corresponding LED response.

**Narration**

The camera recognises each face and sends a packet containing class zero-
eight, a recognition status, and a two-digit face ID. The micro:bit checks
the start marker, class, status and identifier before updating the
display. Unknown faces are rejected instead of being assigned a valid
number.

## 3:05-3:45 Python Output and Hashing

**Visual**

Switch to the laptop monitor. Show a recognised face event, the mapped
number and the resulting digest.

**Narration**

On the computer, the Python monitor receives the face ID, applies the same
number mapping, and creates an HMAC-SHA-256 digest using a secret supplied
outside the repository. The same face and key produce the same result,
while a different key produces a different digest. Raw face photographs,
the hashing secret and human-readable participant names are not stored in
the project output.

## 3:45-4:15 Error and Recovery Test

**Visual**

Show an unknown face and the question mark on the micro:bit LED matrix.
Briefly demonstrate that a restart does not require a source-code change.

**Narration**

An unregistered face shows a question mark and does not create a digest.
Malformed or unrelated packets are rejected safely. After the camera is
restarted, the system returns to the same configured operating state.

## 4:15-4:40 Testing and Agile Process

**Visual**

Show the test summary and the Git graph or burndown chart.

**Narration**

The desktop tests cover valid and malformed packets, all three mappings,
unknown results and hashing behaviour. The Agile backlog and sprint plan
kept software, hardware verification and documentation visible, while the
burndown chart recorded actual remaining work.

## 4:40-5:00 Conclusion

**Visual**

Return to the complete working system and show the GitHub and Bilibili
links.

**Narration**

This project demonstrates a clear face-to-number workflow and a practical
data-protection exercise. Its main limitations are the small face-ID
space, the need for controlled lighting and the absence of a production
biometric security design. Thank you for watching.

## Final Shot Checklist

- Full hardware view
- P1/P2 wiring close-up
- K210 camera screen
- LED values 1, 2 and 3
- Face IDs 0, 1 and 2
- Python monitor with digest
- Unknown-face result
- Git graph
- Burndown chart
- GitHub and Bilibili links

