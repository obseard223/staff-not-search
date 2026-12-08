# 10 — Failure modes

Known ways this system fails, and the designed response:

- **Seat can't read its inputs** (wrong directory, path outside its boundary). → Coordinator mirrors the files into the seat's folder. Never widen the seat's access. (`docs/09-access-boundaries.md`)
- **Tick fires before the files arrive.** → Seat files BLOCKED; solves next tick. Normal, not an error.
- **Task file deleted before the seat runs.** → Coordinator never deletes unhandled packets; handled ones move to `inbox/done/`.
- **Seat goes silent past its expected check-in.** → Captain treats it as stalled and reassigns, with the last verified step handed over so nothing is repeated or submitted twice.
- **Two seats on the same job.** → One name per job. A second seat is added only as an explicit checker.
- **False "done."** → Receipts. A claim without path/size/hash is a claim, not a fact. (`docs/06-receipts-and-evidence.md`)
- **The loop grinds on a stopped operation.** → The stop list, and the rule that a stop is never routed around. (`docs/07-safety-stops.md`)
- **The Brain says it, so it must have been told.** → No: direct handoff to the owner, Brain entry as the record. (`docs/08-brain.md`)
