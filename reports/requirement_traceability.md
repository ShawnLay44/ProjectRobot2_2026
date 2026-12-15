# Project Requirement Traceability

Status date: 15 December 2026

Delivery mode: single-student completion by WuLei

## Delivered Scope

| Requirement | Evidence | Status | Remaining action |
| --- | --- | --- | --- |
| Task 1 LED number cycle | `tasks/task1_led_display.py`; supplied code unchanged; recorded demonstration | Complete | None |
| Task 2 registered faces show numbers | `tasks/task2_face_recognition.py`; slots 0 and 1 map to 1 and 2; recorded demonstration | Complete | None |
| Task 2 unregistered face shows `?` | Enhanced parser and ten Task 2 tests; recorded demonstration | Complete | None |
| Task 2 code matches demonstrated behaviour | Explicit `{0: "1", 1: "2"}` map; all other results produce `?`; ten Task 2 parser and framing tests | Complete | None |
| Task 3 SHA-256 demonstration | `third_party/courseware/k210/main.py`; K210 feature hashing; recorded demonstration | Complete | None |
| Original desktop keyed-hash prototype | `microbit/`, `host/`, `tests/`; 14 prototype tests | Complete in software | Keep described separately from K210 SHA-256 |
| Agile planning and tracking | `agile/product_backlog.md`, `sprint_plan.md`, `burndown_chart.xlsx` | Current to 15 Dec | None |
| Single-author Git evidence | `docs/evidence/git-history/`; four GitHub captures embedded in Technical Report | Complete | None |
| Presentation | `reports/Project_Robot2_Opening.pptx` and `Project_Robot2_Presentation.pptx` | Complete | Decide final deck packaging if required |
| Demonstration video | <https://www.bilibili.com/video/BV1zYUKzREPN/> | Uploaded | URL already inserted in Technical Report |
| Technical Report | `reports/Technical_Report_Draft.docx` with URL, revised status, test count and Git figures | Updated draft | Export final PDF and inspect layout |
| Socio-Technical Analysis | `reports/Socio-Technical_Analysis_Draft.docx` aligned with two-slot Task 2 and separate hashing flows | Updated draft | Export final PDF and inspect layout |
| Career Development Plan | `reports/CDP_Report_Draft.docx` with personal goals, Arm analysis and separate CV plan | In progress | Publish CV/portfolio and replace placeholders; export PDF |
| English submission content | English task code, Agile records and reports; internal Chinese recording guide separated | In progress | Confirm final PDFs/slides/video before submission |
| Final release | Checklist and repository updates in progress | In progress | Verify links, PDFs, repository clean state and submit by 20 Dec |

## Automated Verification

Command:

```powershell
python -B -m unittest discover -s tests -v
```

Latest saved result:

```text
Ran 24 tests in 0.003s

OK
```

The suite contains 14 tests for the earlier desktop prototype and 10 tests
for the enhanced Task 2 implementation.

## Task 2 Behaviour Matrix

| K210 result | Expected LED | PC terminal event | Automated coverage |
| --- | --- | --- | --- |
| Registered slot 0: `$08Y00,#` | `1` | `FACE,0` | Pass |
| Registered slot 1: `$08Y01,#` | `2` | `FACE,1` | Pass |
| Other recognised slot: `$08Y02,#` | `?` | None | Pass |
| No registered match: `$08N,#` | `?` | None | Pass |
| Malformed class, status, digits or length | No LED change | None | Pass |
| 2-second timeout | Display clears | None | Implemented in final program; hardware observed |

## Release Gate

The implementation and demonstration are complete. Release should proceed
only after:

- final report PDFs export and render clearly;
- the one-page CV and any broader portfolio are published publicly;
- the CDP placeholders are replaced with working links;
- GitHub and Bilibili URLs are checked in a private browser session;
- the repository is clean and the final commit is pushed to `main`;
- the work is submitted before 20 December 2026.
