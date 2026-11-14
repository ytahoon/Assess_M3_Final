# ASSESS — Team M³Y · CSEN 909 · Milestone 3

**Project:** AI-Assisted Personalized Assessment and Learning Gap Detection for Children  
**University:** German University in Cairo  
**Course:** CSEN 909 Human–Computer Interaction · Winter 2026  
**Source documents:** M1 proposal (`E7B82797_hci_proposal_revised.pdf`); submitted 31-page M2 (`M3Y_HCI_Milestone2_Final_With_AI_Chat_Link.pdf`); official project brief (`HCI Project(1).pdf`).

## Run the fully interactive prototype

**Easiest:** Open `Assess_M3_Standalone.html` directly in Chrome, Edge, Safari, or Firefox. This standalone file includes the CSS and JavaScript.

**Source mode:** Open `index.html` (keep `index.html`, `styles.css`, and `app.js` together). No build command or network connection is required. The application stores only synthetic demonstration state in browser `localStorage`.

You can also run a static server for convenience:

```bash
python3 -m http.server 8000
```

Then open `http://localhost:8000`.

## Two independently reviewable students

Use the **Demo pupil** selector at the top of either interface, or choose **Teacher → Review Queue / Students** and click **Open assessment**.

| Student | Demo exam | Class | Initial state | Fully interactive? |
|---|---|---|---|---|
| **Omar Ahmed** | Math Quiz 03 · Fractions | Grade 4A | OCR verification | **Yes** |
| **Lina Hassan** | Math Quiz 04 · Word problems | Grade 4A | OCR verification | **Yes** |
| Adam Samir | Math Quiz 01 | Grade 4B | Illustrative row | No |
| Sara Mostafa | Mathematics Quiz 02 | Grade 2A | Illustrative row | No |
| Nadia Omar | Science Quiz 01 | Grade 5A | Illustrative row | No |

Omar and Lina have separate OCR corrections, marks, teacher decisions, draft notes, published records, practice answers, and notification state. Switching pupils does not transfer or delete another pupil's work. The remaining three class rows illustrate search/filter behavior; do not claim they are independent working accounts.

## Primary end-to-end demo

1. **Student → Upload:** Select the exam and language (Step 1); add two images or select a two-page PDF (Step 2); preview and submit (Step 3). The **Take Photos demo was intentionally removed** by team request. You may upload an existing photograph through JPG/PNG selection.
2. **Teacher → Review Queue:** Select Omar or Lina. View the original scanned/illustrative paper beside the editable OCR. Question 2 contains the main low-confidence sample.
3. **OCR approval:** Individually verify questions (automatic next-unverified navigation) **or** select **Approve OCR & automatically grade**, read the six-answer summary, and explicitly acknowledge responsibility. If a teacher has requested a rescan, submission must be repaired first. No separate Run AI Grading action exists.
4. **Grade review:** Inspect original handwriting, OCR, proposed mark and explanation. Keep/override marks and undo, or explicitly **Accept all AI marks** from the summary dialog. Grade confirmation does **not** publish the student result.
5. **Learning-gap review:** Inspect dated question evidence and the isolated-versus-recurring concept map. Confirm/reject the gap; independently choose Confirm/Dismiss/Monitor for support; optionally add notes.
6. **Teacher feedback:** Edit encouraging feedback and concrete practice, save a draft, then **Publish & notify student**.
7. **Results:** The teacher may inspect the publication details and pupil-specific report without switching to the child's view. Student **My Progress**, **Messages**, **Practice**, and approved historical grades update only after publication.
8. Repeat Steps 2–7 for Lina to confirm that her review is independent of Omar's.
9. **Reset demo** resets *both* students' live approvals, uploads, practice responses, drafts, published records and navigation. Seeded historical examples remain. Practice returns to **Not Started**.

## Source code and deliverables

| Filename | Purpose |
|---|---|
| `index.html`, `styles.css`, `app.js` | Editable source for the working browser prototype |
| `Assess_M3_Standalone.html` | Single-file version, easy to run without setup |
| `Assess_M3_Final_HTDs.pdf` | Five-page PDF: cover + 4 interface-level HTD diagrams mapped to M2 |
| `Assess_M3_Final_Captioned_Walkthrough.mp4` | **3:27** captioned walkthrough using real captured interface states; silent, not human narration |
| `Walkthrough_Narration_Guide.md` | Timecoded guide for recording a live narrated demonstration |
| `Requirements_Traceability.md` | All 61 M2 core requirements, with implemented/partial or adapted status |
| `Test_Report.md`, `test_regression.py`, `test-results.json` | Reproducible regression suite and observed results |
| `Submission_Checklist.md` | Submission link, academic integrity, and team contact checklist |
| `AI_Usage_Disclosure.md` | Disclosure guidance; **not** a substitute for complete prompt/chat exports |
| `M3_Submission_Cover.pdf` | Team cover sheet with IDs/tutorials and incomplete contacts clearly identified |
| `Preview_*.png` | Reference screenshots captured from the final verified prototype |

## Usability and HCI decisions

- The original M2 student upload → teacher OCR → automatic AI grading → teacher marks → gap evidence → publication workflow is preserved.
- The team subsequently requested **acknowledged bulk teacher approval** for OCR and marks. It is an explicit human decision; the dialog shows the pending work and warns of consequences. This is a documented modification of the original per-question verification flow, not a claim that every question was inspected individually.
- The team also requested removal of simulated camera capture. File upload still accepts existing photos, but **live scanning/camera capture is not implemented**.
- Information uses desaturated surfaces, strong contrast, readable status labels, buttons with text, accessible focus outlines, no color-only statuses, and no flashing.
- Both user roles can navigate and correct unfinished work; rescan remains a blocking exception until repaired.
- Source scans and feedback are synthetic. No model accuracy claims or actual pupil records are used.

## Limitations and submission steps

1. **The AI/OCR is mocked.** PDFs are previewed in the browser, and a two-page PDF's count is manually confirmed; there is no real backend, file transfer, document parser, model, or production-grade authentication/authorization.
2. **Three extra class rows are illustrative**, not complete independent accounts. Omar and Lina are the two fully interactive cases.
3. **Only exam content and feedback are localized.** Most UI navigation stays English. Other grades are sample examination catalog entries and do not imply grade promotion of the selected demo pupil.
4. **The Figma cloud project was not modified** by this package; verify your connected Figma design if submitting its link.
5. **Video is a silent captioned walkthrough.** The assignment asks for a *recorded* 2–4-minute walkthrough. Verify with the TA whether this meets their interpretation; a live screen recording with team narration is safest. Follow the included narration guide.
6. You still need a verified accessible sharing link to the prototype/video, the actual full AI prompt/chat history, team leader, and full team email addresses. See `Submission_Checklist.md`.

## Optional coded frontend bonus

If claiming the optional code bonus, create a real **public GitHub repository**, upload the source files plus this README, enable GitHub Pages if desired, and verify the repository and deployed app from an incognito browser. Do not submit unverified links.

## Testing

Run:

```bash
python test_regression.py
```

Requires Python packages `playwright`, `Pillow`, `reportlab`, and installed Chromium at `/usr/bin/chromium` (adjust browser executable path for your OS). The suite uses synthetic local data and does not access network services. Its browser tests cover both user roles, upload validation, OCR, grading, evidence, publication, history, practice, reset, German sample, keyboard actions, and screen widths. See `Test_Report.md`.
