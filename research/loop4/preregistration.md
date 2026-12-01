# Loop 4 pre-registration — is the coupled candidates' isotropy advantage transient?

> Committed before any loop-4 computation. **Awaiting research-manager signature.**

D5 (post hoc) reports that the coupled P4 candidates isotropise a response
about twice as much as the current law at T = 12. C25 then showed that the
current law's effect is transient. Loop 4 asks whether the candidates differ.

- Candidate: (h, o) = (10, 13) with the current gate (the D5 candidate with
  the largest effect), compared with the current law on identical inputs.
- Protocol: exactly P3c (`research/loop3/preregistration.md`): L = 64,
  background p = 1/2, ball R = 3, T = 7, 14, 21, 28, 16 seeds `9_000_000 + i`
  (the same seeds as P3c, so the two laws see identical initial data).
- Evolution by the candidate oracle, checked against the candidate's Engine
  tensor for 28 updates on seed 0.
- **Primary:** paired difference |A4_cand(28)| − |A4_cand(7)|. "Effect
  persists" iff its 95% t-interval lies at or below 0.
- **Secondary:** paired |A4_cand(t)| − |A4_current(t)| at each T.
- Prediction: transient as for the current law (anisotropy grows), with the
  candidate at most marginally less anisotropic than the current law at t = 28.
