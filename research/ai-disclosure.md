# AI use disclosure

> Following the zero-trust project's disclosure (COPE, Springer Nature and
> UNESCO guidance). Agents are tools, never authors.

## What agents did

| Role | Agent contribution | Human verification required |
| --- | --- | --- |
| Orchestrator | Drafted the research question, pre-registrations, methodology, ledger and handoff; wrote every script in `research/experiments/`; ran all evidence | Research manager signs each gate (G0–G3); PhDs review protocols and analyses |
| Literature agent | Located and extracted sources into `01-literature-matrix.md` and `references.bib`, under the "not specified" rule; checked DOIs via Crossref and arXiv IDs via the arXiv API | A student re-checks every entry; entries extracted from abstracts only are marked as such |
| Verifier role | Recomputed every manifest hash; cross-checked the single-update charge constraints by an independent brute-force route through the Engine | PhD 3 reviews the P2 derivation in `p2/formulation.md` |
| Critic agent | Hostile-but-fair review in `04-critique.md`, run in a fresh context with access to the artefacts only | Research manager decides which threats block a gate |

## What agents did not do

- They did not change the law, the tensor or any file under `universe24/`.
- They did not sign any gate. Every gate in `03-results.md` reads
  "awaiting sign-off" until a named human approves it.
- They did not invent citations: unverifiable sources are listed as excluded
  in `01-literature-matrix.md` and are absent from `references.bib`.

## Reproducibility of agent-produced results

All dynamics are exact integer arithmetic. Each evidence directory carries a
`results_digest`; rerunning its `command.txt` from a clean checkout must
reproduce the digest bit for bit. The literature extraction is not
deterministic (it depends on what was reachable on 2026-11-30), but every
entry carries the URL it was verified against.
