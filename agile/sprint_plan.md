# Sprint Plan

## Plan Information

| Field | Value |
| --- | --- |
| Project | Project Robot2: Using Agile with micro:bit Robot - Face Recognition |
| Repository owner | ShawnLay44 |
| Planning date | 3 December 2026 |
| Submission target | 19 December 2026 |
| Course deadline | 20 December 2026 |
| Team size | Two students |
| Hardware allocation | One shared Tiny:bit Pro robot |
| Source of work | `product_backlog.md` |

## Delivery Approach

The project uses three short sprints. Each sprint ends with a review of
completed work, a check against the acceptance criteria and an update
to the burndown data.

The final two days are reserved for contingency work. They are not used
to promise new scope and should only be consumed if an item from Sprint
3 remains incomplete.

## Team and Role Ownership

The two students maintain separate GitHub repositories, as agreed with
the instructor. Each repository keeps the role branches required by the
course:

- `product-owner`
- `scrum-master`
- `developer`
- `main`

Role ownership may rotate between students, but every role branch in
each individual repository must contain meaningful and honest evidence
of work performed by that repository owner.

| Responsibility | Primary owner | Support |
| --- | --- | --- |
| Backlog and acceptance criteria | Product Owner | Both students |
| Sprint tracking and impediments | Scrum Master | Both students |
| Software and hardware testing | Developer | Both students |
| Technical Report | Both students | Not applicable |
| Socio-Technical Analysis | Both students | Not applicable |
| Career Development Plan | Individual student | Partner review |
| Presentation and video | Both students | Not applicable |

## Working Agreements

- Test software logic on a computer before reserving the shared robot.
- Record the car owner, board version and test time for each hardware
  session.
- Do not claim work that was not performed.
- Use English for code comments, filenames, screenshots, reports and
  presentation content.
- Commit small, meaningful changes with clear messages.
- Do not commit secrets, personal data or raw face images.
- Update the burndown chart at the end of each working day.
- A task is complete only when its acceptance criteria and Definition
  of Done are satisfied.

## Sprint Cadence

| Event | Timing | Output |
| --- | --- | --- |
| Sprint planning | Start of each sprint | Sprint goal and selected stories |
| Daily coordination | Short check-in each working day | Progress and blockers |
| Sprint review | End of each sprint | Acceptance evidence |
| Retrospective | End of each sprint | One improvement for the next sprint |

## Sprint 1: Build the Testable Software Core

**Dates:** 3–7 December 2026

### Sprint Goal

Establish the repository, Agile evidence and a tested software pipeline
for serial parsing, LED number mapping, unknown-result handling and
keyed face-record hashing.

### Sprint Backlog

| Story | Task | Owner | Estimate | Acceptance evidence | Status |
| --- | --- | --- | ---: | --- | --- |
| US-03 | Define the face-to-number mapping and LED display logic | Developer | 2 h | Source code and mapping tests | In Progress |
| US-03 | Prepare visible number output for IDs 0, 1 and 2 | Developer | 1 h | Unit test or hardware photo | In Progress |
| US-04 | Implement unknown and malformed-result handling | Developer | 1 h | Unit tests and simulator output | In Progress |
| US-07 | Centralise the configured face mapping | Developer | 1 h | One mapping table in source | In Progress |
| US-08 | Implement keyed SHA-256 face-record hashing | Developer | 2 h | Determinism and key-change tests | In Progress |
| US-09 | Move the hashing secret outside source control | Developer | 1 h | Environment-variable usage | In Progress |
| US-10 | Prevent unknown and malformed results from hashing | Developer | 1 h | Exclusion tests | In Progress |
| US-13 | Write backlog, sprint plan and burndown data | Product Owner / Scrum Master | 4 h | Committed Agile files | In Progress |
| US-14 | Create role branches and contribution history | Both students | 2 h | Remote branch evidence | In Progress |
| US-22 | Record hashing limitations for the report | Product Owner | 1 h | Report paragraph outline | In Progress |

### Sprint 1 Deliverables

- Product Backlog and acceptance criteria.
- Sprint Plan and editable Burndown Chart.
- Working desktop simulation.
- Passing protocol, mapping and hashing tests.
- Commits on `product-owner`, `scrum-master` and `developer`.

### Sprint 1 Review Questions

- Do all recognised face IDs map to the intended LED values?
- Do unknown and malformed inputs avoid creating hashes?
- Can a second reviewer understand the mapping and hashing logic?
- Are current task statuses accurately reflected in the burndown?

## Sprint 2: Integrate and Verify the Robot

**Dates:** 8–12 December 2026

### Sprint Goal

Run the tested software on the Tiny:bit Pro hardware, verify K210 face
recognition and demonstrate face-to-number-to-hash processing with three
enrolled faces.

### Sprint Backlog

| Story | Task | Owner | Estimate | Acceptance evidence | Status |
| --- | --- | --- | ---: | --- | --- |
| US-01 | Record V1/V2 board version, wiring and power checks | Developer | 2 h | Labeled hardware photographs | To Do |
| US-02 | Verify UART on P1/P2 at 115200 baud | Developer | 2 h | Captured serial packet | To Do |
| US-05 | Enrol and recognise Face A | Both students | 1 h | Camera and LED result | To Do |
| US-05 | Enrol and recognise Face B | Both students | 1 h | Camera and LED result | To Do |
| US-05 | Enrol and recognise Face C | Both students | 1 h | Camera and LED result | To Do |
| US-06 | Record the K1 enrolment sequence | Scrum Master | 1 h | Photos and test notes | To Do |
| US-11 | Run the complete face-to-number-to-hash workflow | Developer | 3 h | Screen recording and log | To Do |
| US-12 | Test known, unknown, no-face and malformed cases | Both students | 3 h | Completed test matrix | To Do |

### Hardware Session Plan

| Session | Primary activity | Evidence to retain |
| --- | --- | --- |
| Session 1 | Inspect and photograph the hardware platform | Board version, wiring and power state |
| Session 2 | Install the micro:bit program and check UART | Terminal packet and LED response |
| Session 3 | Enrol three faces | Encrypted or consenting test participants only |
| Session 4 | Run the integrated workflow | Video footage and digest output |
| Session 5 | Repeat exception and boundary tests | Test matrix and observed results |

### Sprint 2 Deliverables

- Three enrolled test faces.
- Correct LED values for all three recognised faces.
- Unknown face and malformed packet behaviour.
- End-to-end computer output containing the face ID, LED value and
  keyed digest.
- Hardware photographs and test records for the Technical Report.

### Sprint 2 Review Questions

- Does the actual K210 packet match the parser assumptions?
- Are all three faces mapped consistently?
- Does power cycling preserve the required setup?
- Does the demonstration remain usable under normal indoor lighting?

## Sprint 3: Document, Present and Release

**Dates:** 13–17 December 2026

### Sprint Goal

Convert the tested implementation into the required reports,
presentation and five-minute demonstration, then complete release checks.

### Sprint Backlog

| Story | Task | Owner | Estimate | Acceptance evidence | Status |
| --- | --- | --- | ---: | --- | --- |
| US-15 | Complete Technical Report sections and evidence | Both students | 10 h | Rendered PDF | To Do |
| US-16 | Complete Socio-Technical Analysis Report | Both students | 8 h | Rendered PDF | To Do |
| US-17 | Complete CDP Report and portfolio links | Individual student | 8 h | Rendered PDF and working links | To Do |
| US-18 | Build and rehearse presentation | Both students | 4 h | Final slide deck | To Do |
| US-19 | Record, edit and upload five-minute video | Both students | 6 h | Bilibili URL | To Do |
| US-20 | Run the final deliverable checklist | Both students | 3 h | Signed-off submission checklist | To Do |
| US-21 | Add custom number images if the Must items are complete | Developer | 2 h | Optional LED image evidence | To Do |

### Sprint 3 Deliverables

- Technical Report PDF.
- Socio-Technical Analysis Report PDF.
- Career Development Plan PDF.
- Presentation.
- Five-minute Bilibili video.
- Clean GitHub repository with all required branches and final merge.

### Sprint 3 Review Questions

- Does every report clearly distinguish planned, attempted and completed
  work?
- Do screenshots and video contain English text only except the approved
  school logo?
- Do the GitHub URL and Bilibili URL open without an authenticated
  session?
- Does the video show both the physical interaction and Python output?

## Release Buffer

**Dates:** 18–19 December 2026

The buffer is reserved for:

- correcting rendering, link or submission defects;
- replacing unclear screenshots;
- rerunning the final hardware demonstration if it failed;
- updating the burndown with honest final values;
- submitting before 20 December 2026.

## Capacity and Dependencies

Each student has a nominal capacity of 30 focused hours across the
delivery period. Hardware-dependent tasks must be scheduled when the
shared robot is available.

Critical dependencies are:

1. The robot and K210 module are available.
2. The face-recognition model is loaded on the K210 TF card.
3. The micro:bit program can access P1/P2 without pin conflicts.
4. Three consenting people are available for enrolment.
5. GitHub access remains configured.
6. Report templates and cover requirements remain unchanged.

## Burndown Update Rules

- The total scope is the sum of story points in the Product Backlog.
- Completed points are recognised only when the Definition of Done is
  met.
- Remaining points use the formula:

```text
story points × (1 − progress) for items that are not Done
```

- A blocked task remains in the remaining total.
- Add the actual remaining value at the end of each working day.
- Leave future actual values blank rather than entering zero.
- Record scope changes beside the sprint review and update the Product
  Backlog before changing the burndown baseline.

## Impediment Log

| Date opened | Impediment | Owner | Resolution | Date closed |
| --- | --- | --- | --- | --- |
| 3 Dec 2026 | Hardware is not currently available | Scrum Master | Complete software and Agile work first | Open |
| 3 Dec 2026 | GitHub direct connection failed | Developer | Configure Git to use the local proxy | 3 Dec 2026 |
| 3 Dec 2026 | GitHub authentication failed | Developer | Re-authenticate with GitHub device login | 3 Dec 2026 |

## Sprint Review Record

Complete these fields at the end of the sprint:

| Sprint | Planned points | Completed points | Accepted stories | Main evidence | Review outcome |
| --- | ---: | ---: | --- | --- | --- |
| Sprint 1 | 27 |  |  |  |  |
| Sprint 2 | 33 |  |  |  |  |
| Sprint 3 | 45 |  |  |  |  |

## Retrospective Record

At each retrospective, record:

- one practice that helped delivery;
- one problem that slowed delivery;
- one concrete change for the next sprint.

