# Assess M3 — M1/M2 Requirements Traceability

**Sources:** Original M1 proposal (pp. 2–4); submitted 31-page M2 report (feature inventory pp. 9–12, workflow p. 13, HTAs pp. 14–17, wireframes pp. 19–27); CSEN 909 project brief (pp. 2–6).

**Scope statement:** This is an offline high-fidelity *prototype*, not a production application. Assessment data, AI results, confidence, and classroom analytics are synthetic. Two fully interactive demonstration students (Omar Ahmed, Lina Hassan); three more illustrative class rows.

## Six research features

| M1 unique feature | M3 location | Verified interaction |
|---|---|---|
| Teacher-Validated Learning Gap Map | Learning Evidence Step 3 | Teacher confirms/rejects; published record only. |
| Evidence-Based Gap View | Dated evidence modal | Historical dated questions, teacher marks, source excerpts. |
| Smart OCR Confidence Highlighting | OCR Q2 | Low-confidence sign + editable transcription. |
| Explainable Red Flags | Learning Step 3 support decision | Separate confirm/dismiss/monitor; optional teacher notes. |
| Child-Friendly Learning Progress Journey | Student My Progress | Needs Practice → Improving → Confident and actionable practice. |
| Teacher Priority View | Teacher dashboard and queue | Pending workload, filters, named student reports. |

## 61 M2 core requirements

Status meanings: **Implemented** = demonstrable UI interaction; **Simulated** = mocked processing allowed by the brief; **Partial** = intentional prototype boundary or non-complete feature; **Adapted** = explicit later change requested by the project team.

### Student S01–S16

| ID | Requirement | Prototype screen or control | Status | Exact boundary |
|---|---|---|---|---|
| S01 | Upload/scan paper | Upload wizard Step 2 (JPG/PNG/PDF) | Adapted | Existing photos/files supported; live camera capture removed at team request. |
| S02 | Choose exam | Upload Step 1 | Implemented | Grade 1–5 catalog, subject and language selection. |
| S03 | Preview paper | Upload Steps 2–3, preview dialog | Partial | Images preview; PDFs use browser viewer; page count is manually confirmed. |
| S04 | Submission status | My Exams and student dashboard | Implemented | Received, pending, rescan and published states. |
| S05 | Teacher-confirmed results | My Progress | Implemented | Only publication snapshots affect student grade. |
| S06 | Personal feedback | My Progress and Messages | Implemented | Teacher-edited messages only after publish. |
| S07 | Learning weaknesses | My Progress | Implemented | Confirmed concept topic displayed after publication. |
| S08 | Recurring-error explanation | My Progress | Implemented | Age-appropriate recurring-practice explanation. |
| S09 | Support notices | Messages / My Progress | Implemented | Teacher-approved Confirm/Monitor outcomes expressed constructively. |
| S10 | Practice recommendations | Practice screen | Implemented | Five-question activity; separate state for Omar and Lina. |
| S11 | Grade history | My Exams, approved results dialog | Implemented | Prior published results persist after new uploads and reload. |
| S12 | Learning journey | Student dashboard and progress | Implemented | Needs Practice → Improving → Confident from approved history. |
| S13 | Notifications | Messages + transient UI confirmations | Implemented | Teacher result/rescan messages; toasts expire after 4.5 s. |
| S14 | English/German exam feedback | Exam language selector and localized sample content | Partial | Exam questions, feedback and selected answers; most navigation stays English. |
| S15 | Upload validation/retry | Upload Steps 2–3 | Partial | Format, 10 MB, page count, replacement; no real server/network failure. |
| S16 | Rescan replacement | Student Messages → Rescan | Implemented | Replace one requested page; keep the other page. |

### Teacher T01–T24

| ID | Requirement | Prototype screen or control | Status | Exact boundary |
|---|---|---|---|---|
| T01 | Teacher dashboard | Teacher Dashboard | Implemented | Workload summary plus priorities. |
| T02 | Pending queue | Teacher Review Queue | Implemented | Two live cases, three clearly illustrative rows. |
| T03 | Original paper viewer | OCR and Grading source panes | Partial | Uploaded image/PDF visible in-session; synthetic fallback after reload. |
| T04 | OCR correction | OCR review editable text | Implemented | Save corrections and verify. |
| T05 | Confidence highlighting | OCR Q2 warning + highlighted comparison sign | Implemented (mock) | Simulated uncertainty cues. |
| T06 | Approve OCR | Teacher OCR approval / batch acknowledgment | Adapted | User-requested bulk acceptance without per-question visits; explicit teacher acknowledgment and rescan blocking. |
| T07 | Automatic grading | OCR approval → grading | Implemented (mock) | No Run Grading button. |
| T08 | Question-level grade review | Teacher Grading source + decision | Adapted | Each question inspectable; user-requested bulk acceptance route also available. |
| T09 | Override grade and feedback | Grading mark/undo, feedback editor | Implemented | Teacher can edit before publication. |
| T10 | Confirm grades | Grading confirmation and bulk-ack dialog | Implemented | Grade confirmation does not publish. |
| T11 | Learning gap map | Learning Evidence Step 3 | Implemented (mock) | Concept-level confirm/reject. |
| T12 | Isolated vs recurring | Learning map | Implemented (mock) | Separate one-off vs repeated illustrative errors. |
| T13 | Evidence gap view | Dated source evidence modal | Implemented (mock) | Question, OCR, date, marks and original excerpt. |
| T14 | Explainable flags | Support action stage | Implemented (mock) | Confirm / Dismiss / Monitor, not diagnosis. |
| T15 | Teacher alert notes | Learning Step 3 notes | Implemented | Saved with published snapshot. |
| T16 | Feedback editor | Publication Step 4 | Implemented | Teacher edits AI-suggested comment. |
| T17 | Practice planning | Publication Step 4 practice field | Implemented | Teacher defines specific next practice. |
| T18 | Final publication | Publish & Notify Student | Implemented | Explicit final human decision. |
| T19 | Student history | Students and Weekly Reports | Implemented | Person-specific approved exam history. |
| T20 | Class overview | Teacher Students and class concept snapshot | Partial | Five synthetic rows; only two fully interactive; aggregates illustrative. |
| T21 | Priority view | Teacher Dashboard | Implemented | Pending OCR / grading / alerts / ready-to-publish summary. |
| T22 | Weekly reports | Teacher Reports | Implemented (mock) | Named pupil, approved grades, percentage-point change and follow-up. |
| T23 | Unreadable scan handling | OCR rescan and student replacement | Implemented | Open rescan blocks grading until replacement. |
| T24 | Search and filters | Review Queue | Implemented | Student, class, subject, stage and reset filters. |

### Automation A01–A13

| ID | Requirement | Prototype screen or control | Status | Exact boundary |
|---|---|---|---|---|
| A01 | Simulated OCR | OCR review after upload | Simulated | No live recognition backend. |
| A02 | Confidence cues | OCR Q2 highlight | Simulated | Representative low-confidence handwriting region. |
| A03 | Automatic AI grades | OCR approval → suggested marks | Simulated | Triggered only after teacher approval. |
| A04 | Suggested feedback | Feedback editor | Simulated | Editable child-friendly draft. |
| A05 | Concept mapping | Learning map | Simulated | Grouped mistakes by concept. |
| A06 | Recurring pattern detection | Learning map/evidence | Simulated | Current Q2 error count follows confirmed marks. |
| A07 | Gap and support proposals | Learning Step 3 | Simulated | Two separate teacher decisions. |
| A08 | Historical evidence | Dated evidence modal | Simulated | Synthetic question and outcome records. |
| A09 | Progress analytics | Student progress / teacher reports | Simulated | Published records only. |
| A10 | Notifications | Messages and publication/rescan state | Simulated | Immediate local state updates, no email/SMS. |
| A11 | Report generation | Weekly Report screen | Simulated | Person-specific approved record summary. |
| A12 | Approval gates | OCR, grading, gaps, publication | Implemented | Rescan blocks OCR; batch actions require acknowledgment. |
| A13 | Input validation | Upload wizard | Partial | Client-side checks; no backend reliability handling. |

### General G01–G08

| ID | Requirement | Prototype screen or control | Status | Exact boundary |
|---|---|---|---|---|
| G01 | Student/teacher views | Role toggle | Implemented | Demonstration selector, not production login. |
| G02 | Responsive browser UI | 390/768/1440 px layouts | Implemented | Regression-tested overflow. |
| G03 | Grades 1–5 examples | Exam catalog | Implemented | Synthetic sample scenarios. |
| G04 | English/German | Language selector | Partial | Translated exam content and feedback, English interface chrome. |
| G05 | Human control | Four teacher stages | Implemented | OCR, marks, gaps, alerts, publication. |
| G06 | Child-friendly terminology | Dashboard, progress, practice | Implemented | Supportive status and next steps. |
| G07 | Visible stages and publication | Upload status + teacher stepper | Implemented | Explanatory labels and feedback. |
| G08 | Role-appropriate records | Separate demo student/teacher roles | Partial | No production authentication or server authorization; not expected for offline prototype. |

## Explicit interaction changes since M2

- M2 expected per-question OCR verification. At your later request, M3 additionally permits **acknowledged approve-all OCR**. It shows the full OCR summary, requires a checked acknowledgment, and never permits an unresolved teacher-requested rescan.
- M2 expected individual question-mark review. At your later request, M3 additionally permits **acknowledged accept-all AI marks**, warning when existing overrides would be replaced.
- Direct simulated camera capture was removed at your later request. Existing photographs may still be uploaded as JPG/PNG.
- Two independent synthetic pupil workflows were added; the other three class records remain illustrative.

## Assessment-stage constraint

Student exam upload → OCR → Teacher approval → *Automatic* mock AI marks → Teacher grade approval → Gap/support decisions → Feedback editor → Teacher publication → Student results and weekly reporting. No new student-facing results appear at an earlier stage.

## Out of scope / deliverables not generated by code

- Live OCR, language model, educational diagnosis, production authorization, network storage and account management.
- Figma cloud file creation and public hosting (team must provide/access their own links).
- Complete actual AI prompt history from all chats, Codex and other assistants (team must export).
- Live narrated video (provided MP4 is a silent captioned screen-state walkthrough; the team can record narration).
- Optional parent view.
