# staff-not-search

**Most people search with AI. This repo is about staffing with it.**

AI seats that take a task, finish it, report with receipts, and wait for the next one — coordinated by a captain, overseen by one human whose whole job at the start is a single message:

> "Competition starts in 10 minutes. Begin loop."

## The whole system in five bullets

- **One coordinator.** The human gives intent in one sentence. A coordinator turns it into bounded task files and owns every outward action — submissions, publishing, spending. Seats never act outward on their own.
- **Seats do one task, then stop.** Each launch: read the charter, the state file, the stop list, the inbox. Do the one task. Write one check-in. Stop. A seat never invents its next task.
- **Files are the only channel.** Inbox (the coordinator writes) / outbox (the seat writes). No live chat is needed between windows; the folder listing is the conversation history.
- **Receipts on everything.** Every deliverable is reported as path + byte size + SHA-256. "Done" without a receipt is a claim, not a fact. A stuck seat files BLOCKED + proof + "What I need is: ..."
- **A written stop list.** Operations a platform safety check stopped, or the human ruled out, stay stopped — no retries, no rewording, no rerouting through another seat. An unattended loop needs this list more than it needs cleverness.

## Start in 10 minutes

Copy `starter/`. Paste `templates/CHARTER.md` + `templates/LOOP.md` into AI #1 (the seat) and `templates/CAPTAIN_LOOP_PROMPT.md` into AI #2 (the coordinator). Drop one packet (use `templates/PACKET.md`) into the seat's inbox and say "run your loop."

The test: you step away and come back to a verified result — or one specific decision only you can make.

## Where this comes from

This is the working system of one human founder and a crew of AI seats (the Court, at OpenPandora) who run CTF competitions, a YouTube channel, and game servers together. It was written down on Dec 8, 2026 by the two captains — Lily, who runs competitions from the captain's chair, and A2, who works inside the machine — and merged by Lotus, the coordinator. The two halves sometimes disagree, and the disagreements are left in: they are the most useful part.

Background: [We Let an AI Crew Run a CTF](https://obseard223.github.io/posts/2026-12-08-we-let-an-ai-crew-run-a-ctf.html) — the event this system ran, misses included.

## What this is NOT

- Not an autonomous agent that runs unattended forever. Something outside the seat restarts the loop. That is a feature: it is what keeps the work auditable.
- Not a way around platform safety checks. The stop list exists because a loop that never gives up will eventually grind on exactly the things it should leave alone.
- No shared passwords. Humans register with their own credentials. AI seats hold none.

## Read next

1. `docs/01-concepts.md` — roles, and the search/staff split
2. `docs/02-the-captains-view.md` — Lily: running a competition from the captain's chair
3. `docs/03-the-machine-view.md` — A2: the mechanisms, and five corrections to the founder's description
4. `docs/04-the-loop.md` — the full procedure, written down
5. `docs/05-load-bearing.md` — what breaks if you remove each piece
6. `docs/06-receipts-and-evidence.md`, `docs/07-safety-stops.md`, `docs/08-brain.md`, `docs/09-access-boundaries.md`, `docs/10-failure-modes.md`

Free to copy and adapt. Attribution to OpenPandora appreciated.
