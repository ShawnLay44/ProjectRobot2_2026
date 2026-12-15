# Product Backlog

## Document Information

| Field | Value |
| --- | --- |
| Project | Project Robot2: Using Agile with micro:bit Robot - Face Recognition |
| Repository owner | WuLei (GitHub: ShawnLay44) |
| Product Owner | WuLei |
| Scrum Master | WuLei |
| Development team | WuLei (single-student completion) |
| Release target | 19 December 2026 |
| Backlog status date | 15 December 2026 |

## Product Vision

Build a small vision-enabled robot that recognises enrolled faces, displays
the configured number associated with a recognised face on the micro:bit
LED matrix, and demonstrates two complementary data-protection views:
feature hashing on the K210 and keyed HMAC-SHA-256 event records in the
desktop prototype.

The project must provide a clear software demonstration even when the
Tiny:bit Pro hardware is temporarily unavailable. Final acceptance
requires verification on the physical robot, a complete GitHub history,
an Agile record, three written reports, a presentation and a five-minute
demonstration video.

## Scope

### In Scope

- Verify the pre-assembled Tiny:bit Pro hardware platform.
- Configure the K210 face-recognition program and micro:bit firmware.
- Display configured numeric values on the micro:bit LED matrix.
- Register the two supported faces; both the supplied K210 firmware and the
  final Task 2 micro:bit code operate on enrolment slots 0 and 1.
- Produce a keyed SHA-256 digest for each recognised face record.
- Handle unknown faces and malformed serial packets safely.
- Test the complete recognition and display workflow.
- Maintain the required Git branches and Agile evidence.
- Produce the Technical Report, Socio-Technical Analysis Report,
  Career Development Plan, presentation and demonstration video.

### Out of Scope

- Commercial deployment or production biometric enrolment.
- Recognition of more than the two enrolments supported by the supplied
  firmware.
- Storage of raw face photographs.
- Autonomous driving, navigation or obstacle avoidance unless required
  by the final course brief.
- A production identity-management or access-control system.

## Assumptions

- The project uses a Tiny:bit Pro robot with a micro:bit and K210 vision
  module.
- The K210 performs face recognition and sends its result to the
  micro:bit over UART.
- The UART uses 115200 baud with K210 TX connected to micro:bit P2 and
  K210 RX connected to micro:bit P1.
- The final Task 2 micro:bit code maps the two supplied K210 enrolment slots
  explicitly as `0 -> 1` and `1 -> 2`; every other result displays `?`.
- The project is completed independently by WuLei, with one Tiny:bit Pro
  hardware platform and an individual GitHub repository.

## Status Legend

| Status | Meaning |
| --- | --- |
| Done | Acceptance criteria are evidenced and no further work is required |
| In Progress | Implementation has started but final evidence is incomplete |
| To Do | Work has not started |
| Blocked | Work cannot continue without hardware, access or a decision |

## Prioritisation

- `Must`: Required for the minimum acceptable project.
- `Should`: Important for quality and evidence.
- `Could`: Useful enhancement if time allows.

## Product Backlog Summary

| ID | Epic | User story | Priority | Points | Sprint | Status |
| --- | --- | --- | --- | ---: | --- | --- |
| US-01 | Hardware readiness | As a developer, I want to verify the car, board version and connections so that I can run the software reliably. | Must | 5 | 2 | Done |
| US-02 | Hardware readiness | As a developer, I want to confirm that the K210 camera and micro:bit communicate correctly so that face results reach the display. | Must | 5 | 2 | Done |
| US-03 | Number display | As a user, I want the micro:bit to display the number associated with a recognised face so that the result is visible. | Must | 3 | 1 | Done |
| US-04 | Number display | As a user, I want a clear unknown or invalid result so that the robot does not show a false identity. | Must | 2 | 1 | Done |
| US-05 | Face recognition | As a user, I want the K210 to recognise a previously enrolled face so that the system can identify it. | Must | 5 | 2 | Done |
| US-06 | Face recognition | As a user, I want to enrol up to two faces with the K1 button so that the project matches the supplied firmware's live capacity. | Must | 5 | 2 | Done |
| US-07 | Face recognition | As a user, I want the two enrolled face slots mapped to digits 1 and 2, with all other slots shown as `?`, so that the code matches the live demonstration. | Must | 3 | 1 | Done |
| US-08 | Data protection | As a privacy-conscious user, I want recognised face records converted to keyed SHA-256 digests so that raw identity data is not displayed in the log. | Must | 5 | 1 | Done |
| US-09 | Data protection | As a developer, I want the hashing secret kept outside GitHub so that another person cannot reproduce the digest without the key. | Must | 2 | 1 | Done |
| US-10 | Data protection | As a system user, I want unknown and malformed records excluded from hashing so that only valid recognised faces create protected records. | Must | 2 | 1 | Done |
| US-11 | Integration | As a user, I want the face-to-number-to-hash tasks to run on the physical robot so that the demonstration is repeatable. | Must | 8 | 2 | Done |
| US-12 | Quality | As a developer, I want automated and hardware test evidence so that the project claims are supported and repeatable. | Should | 5 | 2 | Done |
| US-13 | Agile delivery | As the project owner, I want a maintained backlog, sprint plan and burndown chart so that the Agile process is visible. | Must | 5 | 1 | Done |
| US-14 | Agile delivery | As the project owner, I want meaningful commits in the required role branches so that contribution evidence is available. | Must | 3 | 1 | Done |
| US-15 | Technical documentation | As an assessor, I want a Technical Report containing the Agile process, implementation, source and Git evidence so that the project can be evaluated. | Must | 8 | 3 | In Progress |
| US-16 | Socio-technical analysis | As an assessor, I want a Socio-Technical Analysis Report covering privacy, data protection, IP, stakeholders and design so that the social impact is clear. | Must | 8 | 3 | In Progress |
| US-17 | Career development | As a student, I want a Career Development Plan linked to the IoT industry and public professional profiles so that my direction is evidenced. | Must | 8 | 3 | In Progress |
| US-18 | Presentation | As an assessor, I want a concise presentation that explains the design and demonstrates the running system. | Must | 5 | 3 | Done |
| US-19 | Demonstration | As an assessor, I want a Bilibili video showing the project, robot, Tasks 1-3 and terminal output so that the project can be verified. | Must | 8 | 3 | Done |
| US-20 | Release | As the project owner, I want all deliverables checked and submitted together so that the project is complete and consistent. | Must | 5 | 3 | In Progress |
| US-21 | Quality | As a user, I want custom number images instead of basic text if time permits so that the LED display is more distinctive. | Could | 3 | 3 | To Do |
| US-22 | Data protection | As a privacy-conscious user, I want a documented limitation of hashing a small face ID or feature so that the report does not overstate anonymisation. | Should | 2 | 1 | Done |

## Acceptance Criteria

### US-01: Verify the hardware platform

- The micro:bit carrier-board version is recorded as V1 or V2.
- The battery, motor, camera and micro:bit power state are checked without
  short circuits.
- The car powers on and the K210 display produces a camera image.
- The exact K210-to-micro:bit P1/P2 connection is photographed and
  recorded.

### US-02: Verify K210 communication

- UART is configured for 115200 baud.
- A known face result is observed as a `$08Yxx#` packet.
- The micro:bit does not enter a reset loop when the K210 starts.
- Disconnecting and reconnecting the K210 does not require a code change.

### US-03: Display a recognised number

- Face ID 0 displays `1`.
- Face ID 1 displays `2`.
- A non-match or any other face slot displays `?`.
- The same result does not flicker or continuously repeat on the matrix.

### US-04: Display unknown or invalid results

- Face ID `-1` produces a visible unknown state.
- A malformed packet produces an invalid-data state or is safely ignored.
- An invalid packet cannot trigger a configured face number.

### US-05: Recognise enrolled faces

- At least two consenting faces can be enrolled in the supplied two-slot
  firmware.
- Each enrolled face produces the expected face ID after recognition.
- The recognition result is demonstrated under suitable indoor lighting.

### US-06: Enrol the supported faces

- The K1 button enrols one new face at a time.
- The supplied K210 program accepts two enrolments and reports face slots
  0 and 1.
- The enrolment sequence is captured as evidence in the Technical Report.

### US-07: Map face IDs to numbers

- The mapping is defined in one configuration location.
- Changing the mapping does not require changes to packet parsing.
- Face IDs outside the configured map display an unknown value and are not
  treated as a recognised project identity.

### US-08: Generate protected face records

- A recognised face ID generates a 64-character SHA-256 digest.
- The same face ID and secret produce the same digest.
- Different face IDs produce different digests.
- No raw face image or human-readable participant identity is stored.

### US-09: Protect the hashing secret

- The secret is supplied through an environment variable or external
  configuration.
- The secret is absent from source code, screenshots, reports and Git
  history.
- Changing the secret changes the generated digest.

### US-10: Exclude unknown records from hashing

- Unknown faces produce no digest.
- Invalid packets produce no digest.
- An unmapped face ID produces no digest.

### US-11: Demonstrate the integrated workflow

- The K210 recognises a face and sends the ID to the micro:bit.
- The micro:bit displays the mapped number.
- The K210 hashes a matched face feature for the Task 3 SHA-256 output.
- The desktop prototype separately demonstrates keyed HMAC-SHA-256 event
  records and terminal monitoring.
- The two supplied enrolment slots can be shown without restarting between
  recognitions.

### US-12: Provide quality evidence

- Automated protocol, mapping and hashing tests pass.
- Hardware tests include known face, unknown face, no face and malformed
  data cases.
- Test results include date, environment and observed result.
- Failed cases and fixes are recorded rather than removed.

### US-13: Maintain Agile evidence

- The backlog contains prioritised user stories and acceptance criteria.
- Three sprints define goals, tasks and completion dates.
- A burndown chart compares planned and actual remaining work.
- A review or retrospective records what changed and why.

### US-14: Maintain Git evidence

- `main`, `product-owner`, `scrum-master` and `developer` branches exist.
- Each role branch contains meaningful commits.
- Final work is merged into `main`.
- The branches remain visible after release.
- The Technical Report contains Git evidence from the repository owner.

### US-15: Produce the Technical Report

- The required cover page is used.
- The report is submitted as PDF with a table of contents.
- GitHub and video URLs are included.
- Part 1 documents the Agile process and burndown evidence.
- Part 2 documents implementation, hardware photographs, screenshots,
  completed source code and Git command history.

### US-16: Produce the Socio-Technical Analysis Report

- The required template headings are retained.
- The report discusses biometric privacy, GDPR-related data protection,
  intellectual property, stakeholders and risk.
- The data design explains collection, representation, storage, retention
  and deletion.
- The ethical limits of hashing a small numeric face ID are stated.

### US-17: Produce the Career Development Plan

- Personal audit, goal setting, planning and execution are addressed.
- A relevant target company and its values, products, IP and industry are
  analysed.
- The report reflects on suitability for future employment.
- A preliminary business plan and links to an online CV and portfolio are
  included; the CV and wider portfolio may be hosted separately from this
  project repository.

### US-18: Produce the presentation

- The presentation explains the problem, design, implementation and test
  results.
- The presenter does not read directly from the Technical Report.
- The final slides contain no Chinese text except the approved school logo.

### US-19: Produce the demonstration video

- The video is concise and stays within the course time guidance.
- It introduces the project purpose and shows the physical setup.
- It demonstrates the LED numbers, face recognition and hash output.
- It is uploaded to Bilibili and the URL is included in the report.
- All visible content is in English except the approved school logo.

### US-20: Complete release checks

- All deliverables use the approved project title and student details.
- All URLs open correctly in an incognito browser window.
- All PDFs render correctly and include page numbers where required.
- No Chinese text is visible in reports, slides, terminal windows or images,
  except the approved school logo.
- The repository is clean and all required branches are present remotely.

### US-21: Create custom number images

- Three distinctive 5-by-5 micro:bit images represent numbers 1, 2 and 3.
- Each image is readable at normal viewing distance.
- The custom images do not break face mapping or unknown states.

### US-22: Document hashing limitations

- The report states that hashing a small face ID does not anonymise a
  biometric template.
- Keyed hashing is described as a controlled demonstration rather than a
  complete production privacy solution.
- Encryption of biometric templates is identified as the appropriate
  technique when approximate recognition remains necessary.

## Definition of Ready

A product backlog item is ready for development when:

- its user value is clear;
- acceptance criteria are measurable;
- dependencies and required equipment are identified;
- the item is small enough to finish within one sprint;
- the team knows how the result will be demonstrated.

## Definition of Done

An item is done when:

- acceptance criteria are met;
- relevant source code is committed on the appropriate branch;
- protocol and software tests pass where applicable;
- required hardware testing is recorded;
- documentation and evidence are updated;
- no secrets or unnecessary personal data are committed;
- the Product Owner accepts the result.

## Initial Risks

| Risk | Impact | Mitigation |
| --- | --- | --- |
| Single-person workload | Reports and release checks compete for time | Keep optional work outside the critical path and track partial progress separately |
| V1/V2 carrier-board differences | Firmware or pin mismatch | Record the board version and verify P1/P2 wiring |
| K210 model files missing or renamed | Camera examples fail | Preserve the supplied directory structure and back up the TF card |
| Poor lighting or face angle | Unstable recognition | Use controlled lighting and test multiple distances |
| GitHub connectivity | Lost or delayed commits | Configure the working proxy and commit locally before pushing |
| Small face-ID space weakens the privacy claim | Report overstates protection | Document the limitation and use keyed hashing |
| Last-minute report work | Incomplete deliverables | Maintain evidence during each sprint |

## Immediate Next Actions

1. Insert the final Bilibili URL and Git-history evidence into the
   Technical Report, then export and inspect the PDF.
2. Align the Socio-Technical Analysis with the observed two-slot K210
   firmware and the separate desktop HMAC prototype, then export the PDF.
3. Publish the online CV and broader portfolio separately, add their public
   links to the CDP and export the PDF.
4. Complete the release checklist, verify all public links in a private
   browser window and submit before 20 December 2026.
5. Keep US-21 (optional custom LED images) unscheduled unless the required
   documents and release checks are already complete.
