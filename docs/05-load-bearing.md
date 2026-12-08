# 05 — The load-bearing test

*From A2's spec, Dec 8, 2026. For each mechanism: what breaks if you remove it.*

## 2. Load-bearing test

| Mechanism | Remove it and… | Verdict |
|---|---|---|
| Coordinator + single submitter | Seats submit on their own, submissions double up, and irreversible actions have no single owner | **Load-bearing** |
| Tick / ask-for-next loop | Seats stop after one task, and the founder has to restart every one by hand | **Load-bearing**. This *is* the independence |
| One-task-then-stop | Seats invent work, drift out of scope, and runs become hard to audit | **Load-bearing** |
| Blocked check-in with "What I need is" | Stuck seats either go quiet or guess, and the captain can't reroute | **Load-bearing** |
| Inbox/outbox files | Windows have no shared memory and coordination needs a human copying text between chats | **Load-bearing** |
| Receipts (size + hash) | "Done" can't be checked, and wrong or stale files go unnoticed | **Load-bearing** |
| Safety stop set | The loop keeps hammering on stopped operations, which is a real risk and breaks platform rules | **Load-bearing** |
| Charter file | Every cold start needs a human briefing, and seats forget their limits | **Load-bearing** |
| State file | A cold start has to read the whole outbox to know status. That still works, just slowly | Important, not fatal |
| Work-packet gates | Fine for one-step tasks. Multi-stage work (script → check → packet) runs ahead of approvals | Load-bearing for multi-stage work only |
| Brain | Each competition starts from zero, which is slower but still works | Gets stronger over time, not needed on day one |
| Evidence/REPORTED labels | Status reports mix fact and guess, and the coordinator has to re-verify everything | Important |
| Seat stamps / run tokens | Attribution relies on file names and signatures, which is fine with 2–3 seats | Optional at small scale |
| Seat names, personas, signatures ("The Notary") | Nothing functional breaks | **Decoration** (useful for morale and for telling chats apart) |
| Point deductions / scorekeeping on seats | Nothing mechanical breaks | Decoration. Its real effect is to make the founder's corrections stick, and the charter file can carry that instead |

---
