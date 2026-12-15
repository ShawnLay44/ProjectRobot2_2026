# Presentation Outline

## Presentation Purpose

Explain the project objective, system design, implemented software,
test results and privacy decisions, then demonstrate the face-to-number
workflow on the physical robot.

The spoken presentation should not read from the Technical Report.

## Slide 1: Project Robot2

**On slide**

- Project Robot2: Using Agile with micro:bit Robot - Face Recognition
- Student name
- Course and date

**Speaker point**

Introduce the project as an educational face-recognition robot that
combines a micro:bit display with a K210 vision module.

## Slide 2: Problem and Project Goal

**On slide**

- Recognise up to three enrolled faces.
- Map each recognised face to a clear LED number.
- Demonstrate protected handling of the resulting face record.
- Keep the prototype small, testable and privacy-aware.

**Speaker point**

The project is not a production identity system. It is a controlled
demonstration of embedded integration, recognition data flow and
responsible biometric handling.

## Slide 3: System Architecture

**Visual**

```text
K210 camera -> UART 115200 baud -> micro:bit LED matrix
                                  |
                                  +-> USB serial -> Python monitor -> keyed digest
```

**Speaker point**

Explain that the K210 performs recognition while the micro:bit handles
the visible result and forwards events to the Python monitor.

## Slide 4: Hardware Platform

**Visual**

- Photograph of the complete Tiny:bit Pro car
- Close-up of the micro:bit carrier board
- Close-up of the K210 camera and P1/P2 connection

**Speaker point**

Identify the board version and explain the UART connection. Do not claim
a step that was not performed.

## Slide 5: Number Display

**Visual**

- Table showing face IDs 0, 1 and 2 mapped to LED values 1, 2 and 3
- Photograph or video frame of the LED matrix

**Speaker point**

Only configured face IDs receive a number. Unknown and malformed results
use separate visual states so they cannot be mistaken for a valid
identity.

## Slide 6: Face Recognition

**Visual**

- K210 camera screen showing the enrolled face
- K1 enrolment step
- Face ID returned by the camera

**Speaker point**

Describe the three-person enrolment and the `$08Yxx#` serial packet. The
frame contains the class, recognition status and two-digit face ID.

## Slide 7: Face Data Protection

**Visual**

- Simplified flow from face ID to HMAC-SHA-256 digest
- Example 64-character digest
- Statement that raw photographs and the secret are not stored

**Speaker point**

Explain deterministic keyed hashing, key sensitivity and why a hash of a
small face ID is not equivalent to anonymising a full biometric
template.

## Slide 8: Testing

**Visual**

| Test area | Result |
| --- | --- |
| K210 protocol parsing | Pass |
| Face-to-number mapping | Pass |
| Unknown and malformed input | Pass |
| Keyed hashing | Pass |
| Total automated tests | 24 pass |
| Physical Task 2 demonstration | Two enrolled faces show 1 and 2; unregistered face shows `?` |

**Speaker point**

Show that the parser rejects malformed data, that mapping and hashing
behaviour is repeatable, and that the final Task 2 code matches the recorded
two-registration demonstration.

## Slide 9: Agile Delivery

**Visual**

- Product Owner, Scrum Master and Developer branches
- Three Sprint goals
- Burndown chart
- Key impediments and responses

**Speaker point**

Explain how the team controlled scope, managed shared-device time and
used the backlog to keep hardware-dependent work visible.

## Slide 10: Privacy and Professional Responsibility

**Visual**

- Participant consent
- Bystander minimisation
- Limited retention
- Key protection
- Accurate reporting of test limits

**Speaker point**

Describe the practical controls used during testing and the limitations
of the educational prototype.

## Slide 11: Demonstration and Conclusion

**Visual**

- Short live or prerecorded clip showing face recognition, LED output and
  Python digest output
- GitHub URL
- Bilibili URL

**Speaker point**

Summarise the result and state the next step required for a production
system: stronger template protection, broader testing and formal privacy
review.

## Presentation Checklist

- All visible text is English except the approved school logo.
- Terminal paths, window titles and screenshot content contain no Chinese.
- Every hardware claim is supported by a photograph or live result.
- The demonstration shows both physical interaction and Python output.
- The presentation does not read the Technical Report word for word.

