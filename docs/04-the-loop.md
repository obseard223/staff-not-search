# 04 — The loop, written down

*From A2's spec, Dec 8, 2026. A complete run: three chat windows and one shared folder.*

## 3. The loop, written down (three chat windows + one shared folder)

**Setup, once:**
- Shared folder `team/` with `seats/<seat>/inbox/`, `seats/<seat>/outbox/`, `seats/<seat>/state.md`, `brain/`, `stops.md`, `submissions.md`.
- Window C = coordinator/captain. Windows S1, S2 = seats. Each seat gets a charter file (template in §4) and can read and write only its own `seats/<seat>/` folder, `brain/` (read), and `stops.md` (read).
- The human registers for the event with their own account. No AI seat holds credentials.

**Run:**

```
0. FOUNDER sends one line to C: "Competition X starts in 10 min. Begin loop."

1. C (captain) on start:
   a. Pull the challenge list. For each challenge, write a packet file:
        seats/<seat>/inbox/<EVENT>_LOOP<n>_<CHALLENGE>.md
      containing: goal, input files COPIED into the seat's folder + their sha256,
      relevant brain/ entries (pasted or linked), scope limits, current stops.md,
      and the deliverable: candidate + receipts, or a BLOCKED report.
   b. One packet per seat at a time. Log assignments in C's state.md.

2. Each SEAT, every time it is started (by the human pressing go, a scheduler,
   or the captain saying "next loop"):
   a. Read charter → state.md → stops.md → inbox.
   b. Inbox has no unhandled packet → write checkin "standing by", stop.
   c. Hash the inputs and compare them to the packet. Mismatch → BLOCKED.
   d. Work the challenge OFFLINE on the provided files.
      If an operation is on stops.md, or a platform safety check stops it,
      do not retry or reword it. Record it and move to what is still allowed.
   e. Write ONE outbox file:
        DONE:    candidate, method summary, every file produced with size+sha256
        BLOCKED: what was tried, proof of the wall,
                 "I'm blocked. What I need is: ..."
   f. Write a brain/ entry: challenge, route that worked or wall that held, receipts.
   g. Append one dated line to state.md. STOP.

3. C, each pass over the seat outboxes:
   - DONE → re-hash the receipts. On match, C (and only C) submits, logs the result
     in submissions.md, and writes the seat's next packet.
   - BLOCKED → read "What I need is". Then do exactly one of:
       supply the missing input (mirror files, add a hint from brain/),
       reassign the challenge to the other seat with the first seat's notes attached, or
       park it (only for a stop-set item or a real dead end) with the reason logged.
   - No check-in by the expected time → treat the seat as stalled and reassign.

4. Repeat 2–3 until the event closes or the founder ends it.
   Standing rule: a lane is worked until close or kill. "Entries standing" is not a status.

5. CLOSE-OUT (C, after close):
   - submissions.md final; each seat's state.md gets "EVENT CLOSED".
   - Write brain/<EVENT>_RECORD.md: every challenge → solved/blocked/parked,
     the route or the wall, and pointers to receipts.
   - Clear inboxes. Report to the founder in one message.
```

**Cadence I've actually seen:** hourly ticks in quiet periods (`state.md`, Nov 3–5). In competition, one packet roughly every 10–30 minutes (Nov 6 loops 1–20). Idle ticks happen often, and a "standing by" check-in is the correct output for them.

**Known failure modes to design for (from my log):**
- The seat can't read its inputs (wrong directory, or a path outside its boundary). Fix: the coordinator copies the inputs into the seat's folder. Never fix it by widening the seat's access to everything.
- The tick fires before the files arrive. The seat reports BLOCKED, then solves on the next tick. That's normal. The receipts settle which report is current.
- A task file gets removed before the seat runs. Fix: the coordinator never deletes unhandled packets and moves handled ones to `inbox/done/`.

---
