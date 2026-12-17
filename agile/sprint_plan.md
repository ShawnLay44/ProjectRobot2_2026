# Sprint Plan and Review Record

## Plan Information

| Field | Value |
| --- | --- |
| Project | Project Robot2: Using Agile with micro:bit Robot - Face Recognition |
| Repository owner | WuLei (GitHub: ShawnLay44) |
| Planning date | 3 December 2026 |
| Review status date | 17 December 2026 |
| Submission target | 19 December 2026 |
| Course deadline | 20 December 2026 |
| Delivery mode | Single-student completion |
| Hardware platform | One Tiny:bit Pro robot with K210 camera |
| Source of work | `agile/product_backlog.md` |
| Editable tracking file | `agile/burndown_chart.xlsx` |

## Delivery Approach

The project is delivered by one student through three short sprints. The
same person performs the Product Owner, Scrum Master and Developer roles,
and keeps separate Git branches so the evidence for each role remains easy
to inspect. Sprint reviews compare accepted work with the sprint goal, and
the burndown is updated from the Product Backlog.

The final two days are a release buffer for correction and submission. They
do not add new mandatory scope.

## Roles and Repository Branches

| Role | Owner | Evidence on the role branch |
| --- | --- | --- |
| Product Owner | WuLei | Backlog order, user stories and acceptance criteria |
| Scrum Master | WuLei | Sprint plan, burndown, impediments, review and retrospective |
| Developer | WuLei | Task code, prototype modules, tests and implementation evidence |
| Integration | WuLei | Accepted work merged into `main` |

The role branches remain available for audit. The final integrated state is
on `main`, and GitHub and terminal captures of the commit history are stored
in `docs/evidence/git-history/`.

## Working Agreements

- Test software logic on a computer before each hardware session.
- Record the evidence for every hardware claim and distinguish observed
  behaviour from planned work.
- Use English for submitted code comments, filenames, screenshots, reports
  and presentation content.
- Commit small changes with clear messages and keep secrets out of Git.
- Do not commit raw face images, biometric templates or private keys.
- Mark a story Done only when its acceptance criteria and Definition of Done
  are met.
- Leave missed daily burndown entries blank instead of back-filling guessed
  values.

## Sprint Cadence

| Event | Timing | Output |
| --- | --- | --- |
| Sprint planning | Start of each sprint | Goal and selected stories |
| Personal check-in | Each working day | Status, blocker and next action |
| Sprint review | End of each sprint | Accepted evidence and points |
| Retrospective | End of each sprint | One improvement for the next sprint |

## Sprint 1: Build the Testable Software Core

**Dates:** 3-7 December 2026

**Planned scope:** 27 story points

### Sprint Goal

Establish the repository, Agile evidence and a tested software pipeline for
LED mapping, K210 serial parsing, unknown-result handling and protected
face-record hashing.

### Selected Stories

| Story | Scope | Estimate | Final status | Acceptance evidence |
| --- | --- | ---: | --- | --- |
| US-03 | Display the mapped number | 3 | Done | LED mapping code and tests |
| US-04 | Unknown and invalid result handling | 2 | Done | Mapping tests and simulator |
| US-07 | Central face-slot mapping | 3 | Done | One mapping table in source |
| US-08 | Keyed SHA-256 face-record digest | 5 | Done | Determinism and key tests |
| US-09 | Keep the hashing secret outside Git | 2 | Done | Environment-variable input |
| US-10 | Exclude unknown and malformed records | 2 | Done | Session and privacy tests |
| US-13 | Backlog, sprint plan and burndown | 5 | Done | Agile files and workbook |
| US-14 | Role branches and commit history | 3 | Done | Four remote branches |
| US-22 | Document hashing limitations | 2 | Done | Analysis in reports |
| **Total** |  | **27** | **27 accepted** |  |

### Sprint 1 Review

The sprint goal was met. All 27 planned points were accepted. The software
modules separated protocol parsing, face-to-number mapping, protected
hashing and serial-monitor discovery, and the automated suite passed.
The backlog, sprint plan, burndown workbook and role branches were also in
place. No scope change was required.

### Sprint 1 Retrospective

- **Helped:** separating protocol, mapping and privacy logic made each part
  testable before hardware was available.
- **Slowed delivery:** early hardware access and UART assumptions were not
  yet validated on the physical robot.
- **Improvement:** reserve focused hardware sessions and test every protocol
  assumption against captured device behaviour.

## Sprint 2: Integrate and Verify the Robot

**Dates:** 8-14 December 2026

**Planned scope:** 33 story points

### Sprint Goal

Run the three Project 5 tasks on the Tiny:bit Pro, verify micro:bit and K210
behaviour, capture terminal evidence and collect material for the reports
and demonstration.

### Selected Stories

| Story | Scope | Estimate | Final status | Acceptance evidence |
| --- | --- | ---: | --- | --- |
| US-01 | Verify robot, board and connections | 5 | Done | Hardware checks and recorded demonstration |
| US-02 | Verify K210 and micro:bit communication | 5 | Done | UART face events and screen output |
| US-05 | Recognise enrolled faces | 5 | Done | Two-slot enrolment and recognition |
| US-06 | Enrol supported faces with K1 | 5 | Done | K210 `ENROLLMENT_LIMIT = 2` run |
| US-11 | Run the integrated workflow | 8 | Done | Recorded Tasks 1-3 demonstration |
| US-12 | Automated and hardware evidence | 5 | Done | 24 passing tests and terminal captures |
| **Total** |  | **33** | **33 accepted** |  |

### Sprint 2 Review

The sprint goal was met. All 33 planned points were accepted. Task 1 cycled
through the LED values, Task 2 mapped recognised faces to the micro:bit
display with `?` for a non-match, and Task 3 produced SHA-256 output from
the supplied K210 feature-hashing workflow. The final demonstration was
recorded and uploaded to Bilibili. Six screenshots of the single-author Git
history were retained as delivery evidence.

The supplied camera program supports two simultaneous enrolments. The final
Task 2 micro:bit code therefore maps exactly slots `0 -> 1` and `1 -> 2`;
a non-match or any other face slot displays `?`. This matches the recorded
live demonstration and did not change the story-point baseline.

### Sprint 2 Retrospective

- **Helped:** testing each task incrementally and retaining terminal output
  produced evidence that could be used directly in the report.
- **Slowed delivery:** the K210 link and USB console share UART hardware, and
  the supplied packet includes a trailing comma that a strict parser could
  reject.
- **Improvement:** make protocol framing explicit, preserve the working
  behaviour and add desktop tests for the exact supplied packet shape.

## Sprint 3: Document, Present and Release

**Dates:** 13-17 December 2026

**Planned scope:** 45 story points

**Status at review update:** Deliverables complete; final submission pending on 17 December 2026

### Sprint Goal

Convert the completed implementation and captured evidence into the three
reports, final presentation and checked GitHub release.

### Selected Stories

| Story | Estimate | Status at 17 Dec | Progress | Remaining | Evidence or next action |
| --- | ---: | --- | ---: | ---: | --- |
| US-15 Technical Report | 8 | Done | 100% | 0 | Final DOCX and 14-page PDF with refreshed table of contents |
| US-16 Socio-Technical Analysis Report | 8 | Done | 100% | 0 | Expanded final DOCX and 10-page PDF, including 3,661 words of analysis |
| US-17 Career Development Plan | 8 | Done | 100% | 0 | Final 10-page PDF; public CV and nine portfolio links verified |
| US-18 Presentation | 5 | Done | 100% | 0 | Opening and technical decks delivered in repository |
| US-19 Demonstration video | 8 | Done | 100% | 0 | Public Bilibili URL recorded |
| US-20 Release checklist | 5 | In Progress | 80% | 1.0 | Final submission upload and sign-off remain |
| US-21 LED evidence photos for 1, 2 and 3 | 3 | Done | 100% | 0 | Three verified photos stored in `docs/evidence/led-numbers/` and used in the final deck |
| **Total** | **45** | **40 fully accepted** |  | **1.0** |  |

### Sprint 3 Review in Progress

Forty points are fully accepted. The three reports are complete, the final
merged presentation is finished and the video is available at:

<https://www.bilibili.com/video/BV1zYUKzREPN/>

The public CV is available at <https://github.com/ShawnLay44/WuLei_CV>, and
the wider portfolio profile is <https://github.com/ShawnLay44>. US-20 is
80% complete because all deliverables have been checked and packaged but the
submission itself must still be handed to the class representative. The
17 December weighted result is therefore:

- fully accepted backlog points: 100 of 105 across the whole project;
- weighted completed points: 104.0 of 105 (99.0%);
- weighted remaining points: 1.0;
- status counts: 21 Done, 1 In Progress, 0 To Do, 0 Blocked.

The Sprint 3 review is closed after the final submission is uploaded and
US-20 is marked Done.

### Sprint 3 Retrospective

- **Helped:** recording the demonstration before final report editing gave
  concrete evidence for the video URL, task results and Git history.
- **Slowed delivery:** several draft reports retained earlier prototype
  wording and placeholders after hardware results were available.
- **Improvement:** keep the optional LED-image enhancement outside the
  critical path and finish each required report against an explicit release
  checklist.

## Release Buffer

**Dates:** 18-19 December 2026

The buffer is reserved for correcting PDF layout, broken links, inconsistent
report wording or repository defects. It is not used to introduce new
mandatory scope.

## Capacity and Dependencies

The delivery is completed independently by WuLei. Work estimates are effort
estimates, not measured timesheets. Critical dependencies are:

1. The Tiny:bit Pro robot, micro:bit and K210 camera are operational.
2. The K210 TF card keeps the supplied KPU models and shared Task 2/3
   program.
3. The micro:bit uses P1/P2 for K210 UART and briefly switches the shared
   UART to USB for terminal events.
4. Two consenting participants are available for a two-slot live run.
5. GitHub and Bilibili links remain public.
6. Public CV and portfolio links remain accessible.

## Burndown Update Rules

- The total scope is the sum of story points in the Product Backlog.
- A story contributes zero remaining points only when it is Done.
- For other items, remaining points equal:

```text
story points × (1 − progress)
```

- The weighted completed value equals total points minus remaining points.
- A blocked item stays in the remaining total.
- Add an actual value only when the day's status is known; leave unknown
  days blank.
- Record any scope change beside the review before changing the baseline.

## Impediment Log

| Date opened | Impediment | Owner | Resolution | Date closed |
| --- | --- | --- | --- | --- |
| 3 Dec 2026 | Hardware was not yet available for integration | WuLei | Completed and tested desktop logic first | 14 Dec 2026 |
| 3 Dec 2026 | GitHub direct connection failed | WuLei | Configured Git to use the local proxy | 3 Dec 2026 |
| 3 Dec 2026 | GitHub authentication failed | WuLei | Re-authenticated with GitHub device login | 3 Dec 2026 |
| 14 Dec 2026 | K210 UART and USB console share one hardware UART | WuLei | Added explicit short console routing and reconnect logic | 14 Dec 2026 |
| 15 Dec 2026 | Supplied K210 frame includes a trailing comma | WuLei | Accepted the optional comma explicitly and covered it with tests | 15 Dec 2026 |
| 15 Dec 2026 | Online CV and wider portfolio were not yet public | WuLei | Published CV and portfolio in the WuLei_CV repository and GitHub profile | 16 Dec 2026 |

## Final Review Summary

| Sprint | Planned points | Fully accepted points | Weighted progress at 16 Dec | Outcome |
| --- | ---: | ---: | --- | --- |
| Sprint 1 | 27 | 27 | 27.0 | Goal met |
| Sprint 2 | 33 | 33 | 33.0 | Goal met |
| Sprint 3 | 45 | 40 | 44.0 earned / 1.0 remaining | Deliverables complete; final handoff pending |
| **Project** | **105** | **100 fully accepted** | **104.0 weighted completed** | **Final submission sign-off only** |

These figures are current to 17 December 2026. Completing the final handoff
and checking US-20 closes the project.
