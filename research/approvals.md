# Approvals (human decisions)

Agents never sign a gate. This file records decisions made by the project
owner. Each entry quotes the decision and where it was given.

## 2026-11-30 — project owner, in the Claude Code session chat

Decision, verbatim: "Approve and lets go with your recommandations", in
reply to a summary that listed five pending items. Recorded as:

| Item | Decision |
| --- | --- |
| Gates G0–G3 and the loop results (ledger C1–C25, D1–D10, as of commit `da78ec5`) | **Approved** |
| Loop 5: screen face-edge gates acting on more than four slots | **Approved; proceed** |
| Candidate-law screens inside `research/` (AGENTS.md rule 11) | **Approved**; rule 11 amended accordingly |
| CI step verifying committed evidence and the P0 digest | **Approved** |
| Installing a Lean toolchain for formal verification | **Approved by the owner**; still subject to the session's own permission policy |

Approval covers the evidence as committed. Later loops need their own sign-off.

## 2026-12-01 — project owner, in the Claude Code session chat

Decision, verbatim: "Merge , rub loop 6, when ready start working on lean and
puzzle solver". Recorded as: merge the research branch (done: PR #2, CI green
on Python 3.11 and 3.12); run loop 6 (done, `loop6/`); prepare and run the
Lean formalisation and the exhaustive solver search. Running both is blocked
by the session's permission policy on installing tools; the owner has been
told how to allow it.
