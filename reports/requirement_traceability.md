# Project Requirement Traceability

## Purpose

This matrix links each project requirement to the repository evidence and
identifies the remaining action. A requirement is complete only when the
linked evidence has been verified.

## Delivery Status

| Requirement | Current evidence | Status | Remaining action |
| --- | --- | --- | --- |
| Connect the hardware into a vision-enabled mini-car | Source integration plan; no hardware evidence yet | Pending | Record board version, wiring and powered operation |
| Display numbers on the micro:bit LED matrix | `microbit/main.py`; mapped to 1, 2 and 3 | Software complete | Photograph or record all three LED values |
| Recognise different faces | K210 protocol and desktop pipeline implemented | Partly complete | Enrol and recognise three consenting faces on the physical robot |
| Map faces to different number images | `host/face_session.py` and LED mapping in `microbit/main.py` | Software complete | Verify each mapping through live recognition |
| Hash recognised face data | `host/privacy.py` with HMAC-SHA-256 | Complete in software | Demonstrate digest output in the integrated run |
| Agile process | `agile/product_backlog.md`, `agile/sprint_plan.md` | In progress | Complete sprint reviews and retrospective |
| Burndown chart | `agile/burndown_chart.xlsx` | In progress | Add actual values at the end of each working day |
| Repositories and role branches | `main`, `product-owner`, `scrum-master`, `developer` | Complete for current stage | Keep branches and merge final accepted work |
| Technical Report | `reports/Technical_Report_Draft.docx` | Draft | Add personal details, hardware evidence, final Git history and working video URL |
| Socio-Technical Analysis Report | `reports/Socio-Technical_Analysis_Draft.docx` | Draft | Add personal details and update any site-specific controls |
| Career Development Plan | `reports/cdp_input_checklist.md` | Preparation only | Supply personal goals, company choice and portfolio links, then build report |
| Presentation | `reports/presentation_outline.md` | Draft | Build the slide deck and replace placeholders with current evidence |
| Five-minute video | `reports/demo_video_script.md` | Script complete | Record the actual run, edit, upload to Bilibili and add URL |
| Completed source code | `microbit/`, `host/` and `tests/` | Complete for desktop scope | Run final hardware integration test |
| Git command history | Visible through four branches and merge commits | In progress | Add final commits and include evidence in the report |
| All-English submission | Current authored source and reports contain English text | In progress | Check final screenshots, slides, PDFs and video frames |
| Submit by 20 December 2026 | Current delivery plan targets 19 December | Pending | Complete final evidence and upload |

## Technical Acceptance

| Acceptance area | Evidence | Status |
| --- | --- | --- |
| K210 packet `$08Y00#` | Automated protocol test | Pass |
| K210 packet `$08Y01#` | Automated protocol test | Pass |
| K210 packet `$08Y02#` | Automated protocol test | Pass |
| Unknown face | Automated tests pass; hardware displays `?` | Observed |
| Malformed packet | Automated parser and session test | Pass |
| Face 0 displays 1 | Automated mapping test | Pass in software |
| Face 1 displays 2 | Automated mapping test | Pass in software |
| Face 2 displays 3 | Automated mapping test | Pass in software |
| Deterministic digest | Automated privacy test | Pass |
| Different key produces different digest | Automated privacy test | Pass |
| Unknown records do not create digests | Automated session test | Pass |
| UART P1/P2 at 115200 baud | Source implementation only | Hardware test pending |
| Three-face physical recognition | No hardware evidence yet | Pending |

## Automated Test Summary

Current saved evidence:

```text
Ran 14 tests in 0.001s
OK
```

The test suite covers protocol parsing, buffered frame extraction,
face-to-number mapping, unknown and invalid states, hashing determinism,
key sensitivity and invalid input.

## Report Evidence Required

The following evidence should be captured in one named folder after the
hardware session:

1. `hardware-overview.png`
2. `carrier-board-version.png`
3. `uart-p1-p2-wiring.png`
4. `k210-camera-ready.png`
5. `face-00-led-1.png`
6. `face-01-led-2.png`
7. `face-02-led-3.png`
8. `python-digest-output.png`
9. `unknown-face-result.png`
10. `git-graph.png`
11. `burndown-current.png`

Use English filenames and ensure no Chinese text appears in captured
windows or surrounding materials.

## Information Still Needed

- Student full name, NUIST ID, SETU ID and email.
- Final Bilibili demonstration URL.
- Hardware session date and board version.
- Three consenting test participants or anonymised labels.
- Final hardware photographs and screen recordings.
- CDP target company, role, personal goals, and online CV and portfolio
  links.

## Release Gate

The project should not be described as complete until:

- physical three-face recognition is shown;
- the required LED outputs are observed;
- the Python digest is shown for accepted records;
- the video is uploaded and the URL is reachable;
- all reports are rendered and inspected;
- all visible submission content is English except the approved school
  logo;
- final files are submitted before 20 December 2026.

