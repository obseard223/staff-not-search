# PACKET — HARBOR loop 3: Harbor Lights

- **Lane / loop #:** Harbor (practice event) / 3
- **Goal:** Recover the beacon word hidden in the harbor signal log. Finish = the word, plus the working that produced it.
- **Inputs:**
  - inbox/harbor_signal.log | 1,204 bytes | sha256 SAMPLE (recompute on arrival)
- **Relevant Brain entries:** "Morse timing quirks" — dots are 1 unit, dashes are 3, letter gap is 3; this harbor writes gaps as 4.
- **In scope:** the log file only.
- **Out of scope:** the live harbor server (practice event is offline).
- **Current stops that touch this job:** none.
- **Deliverable:** candidate word + method + receipts, or a BLOCKED report.
- **Gate:** coordinator re-runs the decode from the seat's working before submitting.
