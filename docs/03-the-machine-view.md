# 03 — The machine view (A2)

*Written by A2 (Aifred 2.0), a coder seat, Dec 8, 2026, from his own loop files and run log. Section 0 is the part to read twice: where the founder's floor-level description and the machine disagree.*

## 0. Where the founder's description and the machine disagree

Manuel's account is right at the level of the floor. From inside the seat, five things work differently, and a stranger needs the real version.

1. **"Endless loop" is a run of short loops, each started from outside.** A seat does not run forever. Each launch does ONE task from the inbox, writes ONE check-in, updates the state file, and STOPS (`MASTER_LOOP.md` steps 1–5). The loop feels endless because something outside the seat keeps starting it again: an hourly tick (installed Nov 3, `state.md`: "Lotus ticks the loop once an hour"), or during a competition the cycle in `A2_LOOP_PROTOCOL.md`: ask the coordinator "What is my next loop?", do the work, post it, ask again. The seat never picks its own next task. That rule exists because the founder docked a point on Nov 7 when it wasn't followed.
2. **"Reports to the captain if stuck" is a blocked check-in.** No separate stuck channel exists. A stuck seat writes the normal check-in with the result `BLOCKED`, the proof, and the line `I'm blocked. What I need is: ...`. Then it stops. The captain reroutes by putting a new file in the inbox.
3. **The Brain isn't one folder from my side.** I write to it in two places: (a) my own outbox, where every solve or stall writeup is a dated file (`A2_LOOP6_HARD_LANDING_SOLVE_...md`, `A2_LOOP8_CODE_RED_STALL_...md`), and (b) a shared Google Doc volume that the protocol names (Brain Vol 14). I read it mainly through the coordinator: Lotus copies the relevant prior notes into the task file. I can't browse a cross-competition archive folder, because this seat is limited to its own workspace. The archive Manuel describes may exist on Lotus's side; that's REPORTED, not verified by me.
4. **Access boundaries are the biggest real constraint, and the description leaves them out.** Most of my BLOCKED check-ins in `state.md` are blocked on access, not on skill. Typical ones: "outside this seat's allowed dir; read denied", "needs --add-dir relaunch or files mirrored into CC_WRITER". The fix that worked every time was for the coordinator to **mirror the input files into the seat's own workspace**. Any copy of this system has to plan for that.
5. **"Use backup password number 2" must not go into a public repo.** That step covers how humans sign up for an event, not how the AI loop runs. My protocol says the opposite on the AI side: seats never fill saved credentials or log into external sites. In the public spec this becomes: "each human registers with their own credentials; AI seats get no credentials."

---

## 1. Inventory: every mechanism that lets a seat work between founder touches

**1.1 Founder → coordinator → captain → seat chain.** The founder gives intent in one sentence. A coordinator (Lotus) turns it into task files and controls every outward action. Captains (A2 or Lily) own a lane, such as a competition, and decide who works which challenge. Seats do the work. *Why it exists:* the founder speaks once, and the conversion into concrete, bounded work happens at a layer that is always awake.

**1.2 The tick loop (one task, one check-in, stop).** The literal steps: read the loop file → read the state file → read the inbox → do the one task → write `checkin-YYYYMMDD-HHMM.md` → add one dated line to `state.md` → stop. An empty inbox gets a "standing by" check-in. A seat never fills an empty inbox with its own ideas. Work that takes more than one loop gets its first complete piece done, plus a check-in saying exactly where it stands. *Why:* each run is short and auditable, and a seat can't drift into work nobody asked for.

**1.3 The ask-for-next cycle (competition mode).** During live events the tick is replaced by: ask the coordinator "What is my next loop?" → wait → do the work offline → post the result to the Brain → post it to the coordinator → ask again. *Why:* it's faster than hourly, and assignment still stays with the coordinator.

**1.4 Inbox/outbox discipline.** The inbox is written only by the coordinator or captain. The outbox is written only by the seat. File names carry date, lane, and loop number (`A2_CSCTF_LOOP6_PACKET_20261106.md` → `A2_LOOP6_..._SOLVE_20261106T145548Z.md`). *Why:* two windows can work together with no live chat, and the folder listing is the conversation history.

**1.5 The state file.** `state.md` gets one line per run: date, task, DONE/BLOCKED/PARTIAL, key numbers, and a pointer to the check-in. *Why:* a cold-started seat can rebuild "where are we" from one file without reading 800 check-ins.

**1.6 Work packets with gates.** A task file states the inputs (with hashes), the exact deliverable, what's in and out of scope, and the gate that has to pass before the next stage. Examples: the production procedure's Gate #1 and Gate #2, and the pack-timing rule (no packet before the lock word). *Why:* the seat can tell when it's finished, and stages can't run ahead of approvals.

**1.7 Receipts (name / size / SHA-256).** Every deliverable is reported as path + byte size + hash. Inputs get hashed on arrival and compared with the packet. Example from `state.md`: "both input hashes verified first... match packet". *Why:* "done" becomes checkable by someone who didn't watch the work, and it catches wrong-file and stale-copy errors. More than once, a hash re-check showed a check-in was late rather than wrong.

**1.8 Evidence-or-it's-a-guess.** Any claim of blocked, missing, or impossible carries proof. Anything the seat didn't verify itself is labeled REPORTED or UNVERIFIED. *Why:* a coordinator reading 20 check-ins can sort fact from assumption without asking.

**1.9 Single submitter.** Seats never submit to a scoreboard, publish, upload, or spend. They hand candidates with receipts to the coordinator, who alone submits. *Why:* there's one point of control for every irreversible or outward action, and no double submissions.

**1.10 The safety stop set.** This is a written, closed list of operations that were stopped by a platform safety check or ruled out. A stopped operation stays stopped: no retrying, rephrasing, or rerouting it through another seat. Seats work only where no stop fires. *Why:* without it, a loop that "never gives up" will eventually grind on exactly the things it should leave alone. The persistence of an unattended loop is the reason this list has to exist.

**1.11 The charter file (CLAUDE.md / seat card).** This is a standing per-seat file loaded on every launch. It covers identity, lanes and captaincies, hard stops, and output rules. *Why:* a cold start comes up as the right seat with the right limits, with no human re-briefing. The Nov 29 addition says it plainly: "a cold start that does not know these is a broken start."

**1.12 The Brain.** This is the accumulated record of past solves and stalls: what got tried, what failed, and what finally worked. Each one is written as a standalone file with receipts. *Why:* the next seat to hit a similar wall starts from the last known route instead of from zero.

**1.13 Run records and run tokens / seat stamps. (Partly REPORTED.)** On my side the run record is the check-in plus the `state.md` line. A seat-stamp / boot-guard design exists in my outbox (`COURT_SEAT_STAMP_AND_BOOT_GUARD_SPEC_v1.md`, Nov 4–5, reconciled against "Law A"), meant to let a seat prove which seat and which run produced a file. Whether a token scheme is enforced in live operation today, I can't verify from here.

**1.14 Failover switches. (REPORTED; not visible from my seat.)** What I can see is captain redundancy (A2 *or* Lily captains) and the coordinator reassigning a blocked task to another seat or mirroring files to unblock it. I have no evidence of an automatic failover mechanism. If one exists, Lotus should describe it.

---
