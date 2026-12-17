# Project Requirement Traceability

Status date: 17 December 2026

Delivery mode: single-student completion by WuLei

## Delivered Scope

| Requirement | Evidence | Status | Remaining action |
| --- | --- | --- | --- |
| Task 1 LED number cycle | `tasks/task1_led_display.py`; supplied code unchanged; recorded demonstration | Complete | None |
| Task 2 registered faces show numbers | `tasks/task2_face_recognition.py`; slots 0 and 1 map to 1 and 2; recorded demonstration | Complete | None |
| Task 2 unregistered face shows `?` | Enhanced parser and ten Task 2 tests; recorded demonstration | Complete | None |
| Task 2 code matches demonstrated behaviour | Explicit `{0: "1", 1: "2"}` map; all other results produce `?`; ten Task 2 parser and framing tests | Complete | None |
| Task 3 SHA-256 demonstration | `third_party/courseware/k210/main.py`; K210 feature hashing; result displayed directly on the camera module screen and recorded | Complete | None |
| Original desktop keyed-hash prototype | `microbit/`, `host/`, `tests/`; 14 prototype tests | Complete in software | Keep described separately from K210 SHA-256 |
| Agile planning and tracking | `agile/product_backlog.md`, `sprint_plan.md`, `burndown_chart.xlsx` | Current to 17 Dec | None |
| Single-author Git evidence | `docs/evidence/git-history/`; four GitHub captures embedded in Technical Report | Complete | None |
| Final presentation | `reports/Project_Robot2_Final_Presentation.pptx` and `.pdf`; 11 pages, speaker notes and three LED photos | Complete | None |
| LED display evidence | `docs/evidence/led-numbers/led_1.jpg`, `led_2.jpg` and `led_3.jpg` | Complete | None |
| Hardware and face-recognition evidence | Six hardware/K210 overview photos and registered/unregistered result photos under `docs/evidence/`; included in Technical Report Appendix C | Complete | None |
| Burndown evidence | Editable workbook plus rendered chart in Technical Report Appendix D | Complete | None |
| Completed task source listing | Final Task 1, enhanced Task 2, shared K210 and Task 3 PC source reproduced in Technical Report Appendix E | Complete | None |
| Demonstration video | <https://www.bilibili.com/video/BV1zYUKzREPN/> | Uploaded | URL already inserted in Technical Report |
| Technical Report | `reports/Technical_Report.docx` and `.pdf`; 14 pages with refreshed table of contents, URLs, test evidence and four Git figures | Complete | None |
| Socio-Technical Analysis | `reports/Socio-Technical_Analysis_Report.docx` and `.pdf`; 10 pages, 3,661 words, expanded privacy, data protection, IP and ethics analysis | Complete | None |
| Career Development Plan | `reports/Career_Development_Plan.docx` and `.pdf`; 10 pages, approximately 4,000 words, Arm analysis, business plan, CV and portfolio links | Complete | None |
| Online CV and portfolio | <https://github.com/ShawnLay44/WuLei_CV> and <https://github.com/ShawnLay44> | Published | Keep available during assessment |
| English submission content | English task code, Agile records, final reports and slides; internal Chinese recording guide kept outside `reports/` | Complete | None |
| Final release | Reports, final deck, LED evidence, CV, portfolio, video, tests and repository evidence complete | In progress | Hand the final package to the class representative by 20 Dec |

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

The implementation, demonstration, final reports, final presentation and
public professional profiles are complete. The following gates have been
satisfied:

- final report PDFs were exported from the final DOCX files and checked for
  page count, text completeness, links and placeholders;
- the Technical Report is 45 pages including hardware photos, recognition
  results, PowerShell Git evidence, burndown chart and complete task source;
  the Socio-Technical Analysis is 10 pages and the Career Development Plan
  is 10 pages;
- the merged presentation has 11 slides, includes speaker notes and three
  verified LED photos, and contains no draft placeholders;
- the public CV and portfolio links are present in the Career Development
  Plan and the wider portfolio is published on GitHub;
- GitHub and Bilibili URLs remain public;
- the project repository is clean and synchronized with `main`.

The only remaining action is the external package handoff and confirmation,
which must be completed before 20 December 2026.
