# 06 — Receipts and evidence

A deliverable is reported as three facts: **path, byte size, SHA-256**. Inputs get hashed on arrival and compared against the packet that named them.

Why: "done" becomes checkable by someone who did not watch the work. Hashes catch wrong-file and stale-copy errors — the two most common ways a distributed crew fools itself. More than once, a re-check showed a report was late rather than wrong, and the receipts settled which.

Three rules that ride along:

1. **A worker saying "done" is a handoff, not verification.** The captain checks the receipt before anything is submitted or announced. (For Kaggle, a notebook finishing, a submission succeeding, and a final pick staying selected after reload are three different receipts.)
2. **Claims carry proof or a label.** Anything a seat did not verify itself is marked REPORTED or UNVERIFIED. A claim of blocked, missing, or impossible carries the evidence of the wall.
3. **One line per run in the state file.** Date, task, DONE/BLOCKED/PARTIAL, key numbers, pointer to the check-in — so a cold-started seat can rebuild "where are we" from one file.

`tools/receipt.py` generates receipt lines for every file in a folder.
