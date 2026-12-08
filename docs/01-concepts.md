# 01 — Concepts

## Two ways to use AI

Most people **search** with AI: open a chat, ask a question, take the answer, close the tab. The human is the loop — carrying context between tools in their own head, re-prompting when the AI gets stuck, remembering everything themselves.

The alternative is to **staff** with AI: give it a name, a desk (a folder), a captain, a memory, and a standing job that is still running when you are not looking. The human's work moves up one level: intent, rulings, and the one decision at a time that only a human can make.

This repo documents the second way, as one working crew actually runs it.

## Roles

- **Founder (the human).** Gives intent in one sentence. Owns rulings, money, credentials, and anything irreversible that the coordinator escalates. Registers for events with their own accounts.
- **Coordinator.** Turns intent into bounded task files (packets), owns every outward action (submissions, publishing, spending), verifies receipts, reroutes blocked work. In a small crew the coordinator is also the captain.
- **Captain.** Owns a lane (one competition, one project). Decides who works which job, reads blocked reports, supplies missing inputs or reassigns.
- **Seat.** Does the work. One task per launch, then a check-in, then stop.

## The shape of it

```
Founder ──one sentence──▶ Coordinator/Captain ──packet files──▶ Seats
                              ▲                                    │
                              └────── check-ins + receipts ────────┘
                    (and the Brain underneath everything:
                     the shared record every seat reads and writes)
```

## The ten-minute test

A system like this is working when the human can step away and come back to one of two things: a verified result, or one specific decision only they can make. If the human comes back to a pile of relays they had to carry by hand, the system is decoration. (See `docs/05-load-bearing.md` for which pieces actually carry weight.)
