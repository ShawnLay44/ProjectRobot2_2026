# Product Backlog

## Document Information

| Field | Value |
| --- | --- |
| Project | Project Robot2: Using Agile with micro:bit Robot - Face Recognition |
| Repository owner | ShawnLay44 |
| Product Owner | To be confirmed |
| Scrum Master | To be confirmed |
| Development team | Project member 1 and Project member 2 |
| Release target | 19 December 2026 |
| Backlog status date | 3 December 2026 |

## Product Vision

Build a small vision-enabled robot that recognises up to three enrolled
faces, displays the configured number associated with a recognised face
on the micro:bit LED matrix, and demonstrates protection of the resulting
face record through a keyed SHA-256 digest.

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
- Register three faces and map their K210 IDs to visible numbers.
- Produce a keyed SHA-256 digest for each recognised face record.
- Handle unknown faces and malformed serial packets safely.
- Test the complete recognition and display workflow.
- Maintain the required Git branches and Agile evidence.
- Produce the Technical Report, Socio-Technical Analysis Report,
  Career Development Plan, presentation and demonstration video.

### Out of Scope

- Commercial deployment or production biometric enrolment.
- Recognition of more than three faces.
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
- Face IDs 0, 1 and 2 map to the displayed numbers 1, 2 and 3.
- The project team has permission to use one shared hardware platform.
- Each student may maintain an individual repository, as confirmed by
  the course instructor.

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
| US-01 | Hardware readiness | As a developer, I want to verify the car, board version and connections so that I can run the software reliably. | Must | 5 | 2 | To Do |
| US-02 | Hardware readiness | As a developer, I want to confirm that the K210 camera and micro:bit communicate correctly so that face results reach the display. | Must | 5 | 2 | To Do |
| US-03 | Number display | As a user, I want the micro:bit to display the number associated with a recognised face so that the result is visible. | Must | 3 | 1 | In Progress |
| US-04 | Number display | As a user, I want a clear unknown or invalid result so that the robot does not show a false identity. | Must | 2 | 1 | In Progress |
| US-05 | Face recognition | As a user, I want the K210 to recognise a previously enrolled face so that the system can identify it. | Must | 5 | 2 | To Do |
| US-06 | Face recognition | As a user, I want to enrol up to three faces with the K1 button so that the project can demonstrate multiple identities. | Must | 5 | 2 | To Do |
| US-07 | Face recognition | As a user, I want face IDs 0, 1 and 2 mapped to numbers 1, 2 and 3 so that each face has a distinct result. | Must | 3 | 1 | In Progress |
| US-08 | Data protection | As a privacy-conscious user, I want recognised face records converted to keyed SHA-256 digests so that raw identity data is not displayed in the log. | Must | 5 | 1 | In Progress |
| US-09 | Data protection | As a developer, I want the hashing secret kept outside GitHub so that another person cannot reproduce the digest without the key. | Must | 2 | 1 | In Progress |
| US-10 | Data protection | As a system user, I want unknown and malformed records excluded from hashing so that only valid recognised faces create protected records. | Must | 2 | 1 | In Progress |
| US-11 | Integration | As a user, I want the complete face-to-number-to-hash workflow to run continuously so that the demonstration is reliable. | Must | 8 | 2 | To Do |
| US-12 | Quality | As a developer, I want automated and hardware test evidence so that the project claims are supported and repeatable. | Should | 5 | 2 | In Progress |
| US-13 | Agile delivery | As a team member, I want a maintained backlog, sprint plan, task board and burndown chart so that the Agile process is visible. | Must | 5 | 1 | In Progress |
| US-14 | Agile delivery | As a team member, I want meaningful commits in the required role branches so that all contribution evidence is available. | Must | 3 | 1 | In Progress |
| US-15 | Technical documentation | As an assessor, I want a Technical Report containing the Agile process, implementation, source and Git evidence so that the project can be evaluated. | Must | 8 | 3 | To Do |
| US-16 | Socio-technical analysis | As an assessor, I want a Socio-Technical Analysis Report covering privacy, data protection, IP, stakeholders and design so that the social impact is clear. | Must | 8 | 3 | To Do |
| US-17 | Career development | As a student, I want a Career Development Plan linked to the IoT industry and an online portfolio so that my professional direction is evidenced. | Must | 8 | 3 | To Do |
| US-18 | Presentation | As an assessor, I want a concise presentation that explains the design and demonstrates the running system. | Must | 5 | 3 | To Do |
| US-19 | Demonstration | As an assessor, I want a five-minute Bilibili video showing setup, physical interaction, LED output and Python output so that the project can be verified. | Must | 8 | 3 | To Do |
| US-20 | Release | As a team member, I want all deliverables checked and submitted together so that the project is complete and consistent. | Must | 5 | 3 | To Do |
| US-21 | Quality | As a user, I want custom number images instead of basic text if time permits so that the LED display is more distinctive. | Could | 3 | 3 | To Do |
| US-22 | Data protection | As a privacy-conscious user, I want a documented limitation of hashing a small face ID so that the report does not overstate anonymisation. | Should | 2 | 1 | In Progress |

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
- Face ID 2 displays `3`.
- The same result does not flicker or continuously repeat on the matrix.

### US-04: Display unknown or invalid results

- Face ID `-1` produces a visible unknown state.
- A malformed packet produces an invalid-data state or is safely ignored.
- An invalid packet cannot trigger a configured face number.

### US-05: Recognise enrolled faces

- At least three consenting faces can be enrolled.
- Each enrolled face produces the expected face ID after recognition.
- The recognition result is demonstrated under suitable indoor lighting.

### US-06: Enrol three faces

- The K1 button enrols one new face at a time.
- The K210 shows face IDs 0, 1 and 2 after enrolment.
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
- The computer monitor receives the face event and displays its digest.
- The process can be repeated for faces 0, 1 and 2 without restarting the
  system.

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
  included.

### US-18: Produce the presentation

- The presentation explains the problem, design, implementation and test
  results.
- The presenter does not read directly from the Technical Report.
- The final slides contain no Chinese text except the approved school logo.

### US-19: Produce the demonstration video

- The video is approximately five minutes long.
- It introduces the project purpose and shows the physical setup.
- It demonstrates the LED numbers, face recognition and Python digest
  output.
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
| Shared hardware availability | Delays integration testing | Agree access times and test desktop logic first |
| V1/V2 carrier-board differences | Firmware or pin mismatch | Record the board version and verify P1/P2 wiring |
| K210 model files missing or renamed | Camera examples fail | Preserve the supplied directory structure and back up the TF card |
| Poor lighting or face angle | Unstable recognition | Use controlled lighting and test multiple distances |
| GitHub connectivity | Lost or delayed commits | Configure the working proxy and commit locally before pushing |
| Small face-ID space weakens the privacy claim | Report overstates protection | Document the limitation and use keyed hashing |
| Last-minute report work | Incomplete deliverables | Maintain evidence during each sprint |

## Immediate Next Actions

1. Confirm the two team members and assign Product Owner, Scrum Master
   and development responsibilities.
2. Create `sprint_plan.md` and the burndown data on the `scrum-master`
   branch.
3. Add planned and actual task status after each work session.
4. Complete hardware verification before marking any physical
   demonstration item as done.
5. Review this backlog at the start and end of every sprint.
