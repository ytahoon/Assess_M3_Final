# Assess M3 — final browser QA report

**Observed automated result: 24/24 scenario groups passed.** Browser JavaScript errors: **0** (headless Chromium + Playwright). The test details and executable tests are included in `test-results.json` and `test_regression.py`.

## Tested scenarios

1. Initial dashboard, historical approved grades, practice initial state, no camera controls.
2. Three-stage student upload wizard and safe back navigation.
3. Invalid file format and oversized-file error recovery.
4. Actual local JPG/PNG and two-page PDF file selection and previews.
5. Page removal and individual replacement.
6. All-student teacher overview, search/filter, and empty results.
7. OCR consecutive navigation across Q1–Q6.
8. OCR verification auto-advances to next unchecked question; teacher may accept OCR by judgment.
9. Bulk teacher OCR/grading approvals require affirmative acknowledgment.
10. Grade override, undo, recalculated total and error evidence.
11. Evidence inspection and separate learning-gap/support decisions.
12. Unpublished grade/feedback privacy, teacher-only report and student publication.
13. Independent Omar/Lina practice and results.
14. Published historical grade preserved after another upload and reloaded session.
15. Reset during unfinished reviews.
16. Reset after BOTH students publish, including practice, filters and approval states.
17. Both students' names on their individual teacher reports.
18. Student-specific identity and absence of unapproved cross-student changes.
19. Toast messages disappear in 4.5 seconds.
20. Grade 5 German exam and translated practice answers.
21. Keyboard shortcut navigation and Escape modal recovery.
22. Rescan blocks OCR and correctly replaces requested page.
23. Desktop 1440px, tablet 768px, mobile 390px (principal screens, no horizontal overflow).
24. No uncaught JavaScript browser errors.

## Media / artifacts verified

- `Assess_M3_Final_HTDs.pdf` has 5 pages: cover + four mapped hierarchical task designs.
- `Assess_M3_Final_Captioned_Walkthrough.mp4` is 207 seconds (3:27), H.264 1920×1080 with AAC audio stream; content is **captioned and silent**, not human narration.
- `Assess_M3_Standalone_Final.html` combines source HTML/CSS/JS into one file; source build also included.

## Limits and remaining work

This is a strong prototype regression suite, **not every theoretically possible interaction** and not a real-user usability study. No live OCR/AI/server/authentication. The Figma cloud file and public links cannot be tested from this local package. The user must verify viewer permissions, team details and actual full AI prompt history; a real narrated recording may be required by the TA.
