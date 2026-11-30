# 01 — Literature matrix (verified sources only)

Date of verification: 2026-11-30.

## Verification rule

- A source is listed here only if its identifier was resolved during this session and the title, authors and year matched: DOIs through the Crossref API (`api.crossref.org/works/<DOI>`), arXiv IDs through the arXiv API (`export.arxiv.org/api/query`). One source with no DOI (Complex Systems 1987) was checked on the journal's own page and in its published PDF.
- Content claims (method, result, limitations) come only from the parts of each source that were actually read. The "Basis" line in each extraction says what was read: **abstract**, **full text** (with the sections searched), or a **secondary description** (named).
- If a detail is not in the parts that were read, it is written as "not specified". The criticism and Universe24 connection lines are the analyst's assessment, not claims made by the source.
- Publisher landing pages (APS, Elsevier, Springer, IEEE) refused automated access with HTTP 403, 303 or a JavaScript challenge. Abstracts for those papers came from the OpenAlex or OSTI metadata records of the same DOI.
- No citation was reconstructed from memory. Any candidate that could not be verified goes in "Unverified — excluded".

RQ tags: **P1** = load distribution / dispersal against free transport; **P2** = conserved momentum and additive (linear) invariants; **P3** = isotropy emerging from cubic-lattice (2O) symmetry; **BG** = background / framing (reversibility, CA physics, emergent geometry/gravity).

## Matrix

| ID | Citation (authors, title, venue, year) | DOI / arXiv | Method | Key result | Relevance to Universe24 | Verified URL |
|---|---|---|---|---|---|---|
| FT82 | E. Fredkin, T. Toffoli, "Conservative logic", Int. J. Theor. Phys. 21(3–4):219–253, 1982 | 10.1007/BF01857727 | Axiomatic model of computation with reversible, conservative primitives; billiard-ball model | Universal computation is compatible with reversibility and conservation of additive quantities; zero internal dissipation is possible in principle | BG (reversible + additive conservation as design axioms); P2 (additive quantity framing) | https://doi.org/10.1007/BF01857727 |
| MAR84 | N. Margolus, "Physics-like models of computation", Physica D 10(1–2):81–95, 1984 | 10.1016/0167-2789(84)90252-5 | Construction of reversible CA, incl. second-order and 2×2 block (partitioning) rules; BBM CA | RCA give discrete analogues of space, time, locality and reversibility; locally computable invariants (energy analogues) can be built; the BBM conserves kinetic energy but not momentum (fixed mirrors) | BG; P2 (local invariants vs. trivial "remember every cell" invariants; momentum needs explicit design) | https://doi.org/10.1016/0167-2789(84)90252-5 |
| TM90 | T. Toffoli, N. H. Margolus, "Invertible cellular automata: a review", Physica D 45(1–3):229–253, 1990 | 10.1016/0167-2789(90)90185-R | Review: invertibility, partitioning CA, second-order CA, lattice gases, symmetries and invariants | Invertibility of CA is undecidable in general (via reduction from tiling); HPP has spurious row/column momentum conservation; 90° invariance is enough for isotropic diffusion but not for isotropic wavelike transport | P2, P3 (core) ; BG | https://doi.org/10.1016/0167-2789(90)90185-R |
| KAR18 | J. Kari, "Reversible cellular automata: from fundamental classical results to recent developments", New Gener. Comput. 36(3):145–172, 2018 | 10.1007/s00354-018-0034-6 | Survey | Covers Curtis–Hedlund–Lyndon, Garden-of-Eden, invariance of the uniform Bernoulli measure, construction techniques, a 1D reversibility test, undecidability, and computational, intrinsic and physical universality | BG (reversibility theory) | https://doi.org/10.1007/s00354-018-0034-6 |
| HPP76 | J. Hardy, O. de Pazzis, Y. Pomeau, "Molecular dynamics of a classical lattice gas: transport properties and time correlation functions", Phys. Rev. A 13(5):1949–1961, 1976 | 10.1103/PhysRevA.13.1949 | Exact discrete 2D lattice gas; equilibrium analysis; Green–Kubo; simulation | Navier–Stokes-type equations derived; two hydrodynamic modes (sound, vorticity diffusion); correlation tail is a power law after an initial exponential decay | P3 (square-lattice baseline); P2 | https://doi.org/10.1103/PhysRevA.13.1949 |
| FHP86 | U. Frisch, B. Hasslacher, Y. Pomeau, "Lattice-gas automata for the Navier–Stokes equation", Phys. Rev. Lett. 56(14):1505–1508, 1986 | 10.1103/PhysRevLett.56.1505 | Deterministic Boolean lattice gas (hexagonal, per FRI87 §2.2) | A class of deterministic Boolean lattice gases simulates Navier–Stokes. The square-lattice isotropy failure is **not in the abstract**; it is documented in FRI87 and TM90 | P3 (core history) | https://doi.org/10.1103/PhysRevLett.56.1505 |
| WOL86 | S. Wolfram, "Cellular automaton fluids 1: Basic theory", J. Stat. Phys. 45(3–4):471–526, 1986 | 10.1007/BF01021083 | Kinetic equations + Chapman–Enskog; Boltzmann approximation for transport | Slightly modified Navier–Stokes equations in 2D and 3D "with certain lattices"; viscosities computed; corrections beyond Navier–Stokes order given | P3; method template for coarse-graining | https://doi.org/10.1007/BF01021083 (abstract via https://www.osti.gov/biblio/6652247) |
| DLF86 | D. d'Humières, P. Lallemand, U. Frisch, "Lattice gas models for 3D hydrodynamics", Europhys. Lett. 2(4):291–297, 1986 | 10.1209/0295-5075/2/4/006 | Two 3D lattice-gas constructions | 3D Navier–Stokes obtained from (i) a cubic-lattice model with speeds 0, 1, √2 and (ii) a 3D projection of a 4D face-centred hypercubic (FCHC) model | P3 (core: how 3D cubic isotropy is rescued) | https://doi.org/10.1209/0295-5075/2/4/006 |
| FRI87 | U. Frisch, D. d'Humières, B. Hasslacher, P. Lallemand, Y. Pomeau, J.-P. Rivet, "Lattice gas hydrodynamics in two and three dimensions", Complex Systems 1(4):649–707, 1987 | DOI: not specified (none found); journal page verified | Systematic derivation of macrodynamics from Boolean microdynamics; group-theoretic isotropy of tensors | Lattice-invariant tensors up to rank 3 are automatically isotropic, but rank 4 (momentum-flux) is not. HPP fails; triangular FHP and FCHC (and its projection onto the cubic lattice) succeed. "Three dimensional regular lattices do not have enough symmetry to ensure macroscopic isotropy" | **P3 (most relevant)**; P2 (spurious invariants) | https://www.complex-systems.com/abstracts/v01_i04_a07/ |
| HT91 | T. Hattori, S. Takesue, "Additive conserved quantities in discrete-time lattice dynamical systems", Physica D 49(3):295–322, 1991 | 10.1016/0167-2789(91)90150-8 | Not specified (original not accessible); per secondary source: finite linear conditions on local densities, phrased as discrete current laws | Per Caterina & Boghosian (arXiv:0807.3046): finitely many linear conditions suffice to find all additive conserved densities of a given size; conditions take the form of discrete continuity (current) laws | P2 (core method) | https://doi.org/10.1016/0167-2789(91)90150-8 |
| PIV02 | M. Pivato, "Conservation laws in cellular automata", Nonlinearity 15(6):1781–1793, 2002 | 10.1088/0951-7715/15/6/305; arXiv:math/0111014 | Characterization of conserved g: B→R for CA on any discrete abelian group X (incl. Z^D); flux construction; ergodic characterizations | Several equivalent characterizations of conservation laws, plus practical tests (including periodic configurations on Z^D) and a construction of all 1D CA with a given law. Displacement representations for D ≥ 2 left open | **P2 (most relevant)**; P1 (flux/"hydrodynamics" of conserved density flagged as open) | https://arxiv.org/abs/math/0111014 |
| BF98 | N. Boccara, H. Fukś, "Cellular automaton rules conserving the number of active sites", J. Phys. A 31(28):6007–6018, 1998 | 10.1088/0305-4470/31/28/014; arXiv:adap-org/9712003 | Necessary and sufficient condition for number conservation in 1D two-state CA | Enumerates all number-conserving 1D rules for a given neighbourhood size. Some act as pseudo-random walkers with possibly non-Gaussian statistics (numerical evidence) | P2; P1 (conserved-particle transport statistics) | https://arxiv.org/abs/adap-org/9712003 |
| THO16 | G. 't Hooft, *The Cellular Automaton Interpretation of Quantum Mechanics*, Fundamental Theories of Physics, Springer, 2016 | 10.1007/978-3-319-41285-6; arXiv:1405.1548 | Book; classical deterministic models analysed with quantum techniques | Argues that QM (and possibly the Standard Model plus gravity) can be read as a tool for analysing a classical system at its core; discusses Bell, superdeterminism, arrow of time | BG (interpretive framing only) | https://arxiv.org/abs/1405.1548 |
| BB94 | I. Bialynicki-Birula, "Weyl, Dirac, and Maxwell equations on a lattice as unitary cellular automata", Phys. Rev. D 49(12):6920–6927, 1994 (arXiv title: "Dirac and Weyl equations on a lattice as quantum cellular automata") | 10.1103/PhysRevD.49.6920; arXiv:hep-th/9304070 | Nearest-neighbour unitary QCA on a **cubic lattice** with two-component states | Every local unitary automaton on a cubic lattice leads, under natural assumptions, to the Weyl equation in the continuum limit; a Dirac QCA preserves chiral symmetry; sum over histories given | P3 (Lorentz-invariant continuum from cubic-lattice local rule); BG | https://arxiv.org/abs/hep-th/9304070 |
| ANF14 | P. Arrighi, V. Nesme, M. Forets, "The Dirac equation as a quantum walk: higher dimensions, observational convergence", J. Phys. A 47(46):465302, 2014 | 10.1088/1751-8113/47/46/465302; arXiv:1307.3524 | Operator splitting / Trotter–Kato / Lax-type convergence proof | Dirac quantum walk (homogeneous, strictly causal) in all dimensions converges to the Dirac solution, with discrepancy probability O(ε²) | P3 (rigorous continuum-limit template); BG | https://arxiv.org/abs/1307.3524 |
| BDP16 | A. Bisio, G. M. D'Ariano, P. Perinotti, "Special relativity in a discrete quantum universe", Phys. Rev. A 94(4):042120, 2016 | 10.1103/PhysRevA.94.042120; arXiv:1503.01017 | Change of observer defined as symmetry of QCA dynamics (relativity principle) | Recovers the usual Lorentz group at low energy; covariance is nonlinearly distorted at the Planck scale | P3 (Lorentz emergence criterion); BG | https://arxiv.org/abs/1503.01017 |
| BBDPT15 | A. Bibeau-Delisle, A. Bisio, G. M. D'Ariano, P. Perinotti, A. Tosini, "Doubly special relativity from quantum cellular automata", EPL 109(5):50003, 2015 | 10.1209/0295-5075/109/50003; arXiv:1310.6760 | 1D Dirac QCA; invariance of dispersion relation under boosts | Nonlinear Lorentz representation on (ω,k) space with extra invariant k = π/2; relative locality | P3 (lattice-scale deviation from Lorentz); BG | https://arxiv.org/abs/1310.6760 |
| RW00 | T. Regge, R. M. Williams, "Discrete structures in gravity", J. Math. Phys. 41(6):3964–3984, 2000 | 10.1063/1.533333; arXiv:gr-qc/0012035 | Review (piecewise-linear / Regge calculus; 6j-symbol models) | Reviews classical and quantum discrete gravity, 3D state-sum models and 4D generalizations, links to topological theories | BG (emergent geometry/gravity comparison target) | https://arxiv.org/abs/gr-qc/0012035 |
| JAC95 | T. Jacobson, "Thermodynamics of spacetime: the Einstein equation of state", Phys. Rev. Lett. 75(7):1260–1263, 1995 | 10.1103/PhysRevLett.75.1260; arXiv:gr-qc/9504004 | δQ = T dS on all local Rindler horizons with entropy ∝ area | Einstein equation derived as an equation of state | BG (what a gravity claim would have to reproduce) | https://arxiv.org/abs/gr-qc/9504004 |
| BLSV04 | C. Barceló, S. Liberati, S. Sonego, M. Visser, "Causal structure of analogue spacetimes", New J. Phys. 6:186, 2004 (arXiv title: "Causal structure of acoustic spacetimes") | 10.1088/1367-2630/6/1/186; arXiv:gr-qc/0408022 | Analysis of effective-metric causal structure, sonic points/horizons | Effective Lorentzian causal structure arises without Einstein equations; differences from and similarities to GR identified | BG; P3 (emergent light-cone without GR dynamics) | https://arxiv.org/abs/gr-qc/0408022 |
| TE92 | L. Tassiulas, A. Ephremides, "Stability properties of constrained queueing systems and scheduling policies for maximum throughput in multihop radio networks", IEEE Trans. Autom. Control 37(12):1936–1948, 1992 | 10.1109/9.182479 | Queueing stability analysis with activation constraints | A scheduling policy whose stability region contains that of every other policy; region characterized; behaviour outside region studied | **P1 (core)**: benchmark for "capacity-aware" dispersal | https://doi.org/10.1109/9.182479 |

### Verified supplementary sources (not in core matrix)

Each was resolved and matched like the core sources. They are cited in the extractions or are optional comparison targets.

| ID | Citation | DOI / arXiv | Why kept | Verified URL |
|---|---|---|---|---|
| HEN87 | M. Hénon, "Isometric collision rules for the four-dimensional FCHC lattice gas", Complex Systems 1(3):475–494, 1987 | DOI: not specified | Full text states "no suitable three-dimensional lattice exists" (for NS isotropy) and HPP "is not sufficiently isotropic" | https://www.complex-systems.com/abstracts/v01_i03_a05/ |
| BLMS87 | L. Bombelli, J. Lee, D. Meyer, R. D. Sorkin, "Space-time as a causal set", Phys. Rev. Lett. 59(5):521–524, 1987 | 10.1103/PhysRevLett.59.521 | Optional emergent-spacetime comparator (locally finite partial order; scale-dependent effective dimension) | https://doi.org/10.1103/PhysRevLett.59.521 |
| BDT15 | A. Bisio, G. M. D'Ariano, A. Tosini, "Quantum field as a quantum cellular automaton: the Dirac free evolution in one dimension", Ann. Phys. 354:244–264, 2015 | 10.1016/j.aop.2014.12.016; arXiv:1212.2839 | The Bisio–D'Ariano–Tosini paper the brief names (1D Dirac QCA); content not extracted | https://arxiv.org/abs/1212.2839 |
| KAR05 | J. Kari, "Theory of cellular automata: a survey", Theor. Comput. Sci. 334(1–3):3–33, 2005 | 10.1016/j.tcs.2004.11.021 | Alternative Kari survey; content not extracted | https://doi.org/10.1016/j.tcs.2004.11.021 |
| CB08 | G. Caterina, B. M. Boghosian, "An order-preserving property of additive invariant for Takesue-type reversible cellular automata", arXiv:0807.3046, 2008 | arXiv:0807.3046 | Secondary source used for the HT91 content | https://arxiv.org/abs/0807.3046 |

## Per-source extractions

**FT82 — Fredkin & Toffoli 1982.** Basis: full text (abstract and §1) of the author copy (Princeton course archive PDF); bibliographic data via Crossref.
- RQ: Can a model of computation build reversibility and conservation of additive quantities into its axioms? Method: binary conservative-logic gates, then a billiard-ball (elastic collision) model.
- Findings: universal computation is compatible with reversibility and conservation constraints; zero internal dissipation is possible in principle; a perfect gas in a shaped container can reproduce a digital computer.
- Limitations: idealized (perfect elastic collisions, exact initial conditions); stability against noise is not specified in the sections read.
- Criticism: conservation is designed in, so the model says nothing about which invariants emerge without being designed. Connection: Universe24's exact occupation conservation and reversibility are conservative-logic axioms on a lattice. Momentum is a separate question (see MAR84).

**MAR84 — Margolus 1984.** Basis: full text (MIT course-archive PDF), §§1–7.
- RQ: Do RCA support physics-like notions (energy, entropy, conservation laws)? Method: second-order RCA, 2×2 block (partitioning) rules, and a billiard-ball-model CA.
- Findings: an RCA has as many conserved quantities as cells (it can be run backwards), so the useful question is which invariants are *locally computable*. Energy-like counts can be constructed. "Kinetic energy is conserved … Momentum is not conserved, since the mirrors are assumed to be fixed."
- Limitations: 2D, hand-designed rules; no continuum limit derived.
- Connection (P2): reversibility alone gives no local momentum. In Universe24, fixed rotation/turning of channels can act like the BBM's "mirrors" and break momentum conservation, so any momentum must be checked as a local additive invariant.

**TM90 — Toffoli & Margolus 1990.** Basis: full text (author PDF at people.csail.mit.edu/nhm/ica.pdf), sections on undecidability, partitioning, lattice gases (§5.6) and symmetries and conserved quantities (§6).
- RQ: Unified account of invertible CA and their relevance to physics. Method: review with constructions (partitioning, second-order).
- Findings: invertibility is undecidable in general (via Kari's tiling reduction). HPP "separately conserves the horizontal component of momentum on each horizontal row and the vertical component on each vertical column" (spurious conservations). 90° invariance suffices for isotropic diffusion, but isotropic wavelike transport needs 60°-type (six-direction) structure. Partitioning makes reversibility and conservation easy to guarantee.
- Limitations: mostly 2D examples; offers maximum-entropy rule randomization as a heuristic against spurious invariants, with an efficiency cost.
- Connection: Universe24 is effectively a partitioned (edge-pair) rule, so P2 must look for row- or plane-wise spurious momenta like HPP's. For P3, cube symmetry may give isotropic diffusion but not isotropic momentum transport.

**KAR18 — Kari 2018.** Basis: bibliographic data via Crossref. The abstract was read in the University of Turku research-portal record (seen as a search snippet; the portal blocked direct fetch). Full text not accessed.
- RQ/method: survey of classical and recent RCA results.
- Findings (abstract): Curtis–Hedlund–Lyndon, Garden-of-Eden, uniform Bernoulli measure invariance, RCA construction techniques, a 1D reversibility decision method, undecidability, three universality notions.
- Limitations and criticism: not specified (full text not read).
- Connection: background for the reversibility proof obligations in Universe24, and a reminder (TM90) that invertibility is undecidable in general, so reversibility should be certified per rule (e.g. by explicit inverse), as Universe24 does.

**HPP76 — Hardy, de Pazzis & Pomeau 1976.** Basis: abstract (OpenAlex record of the DOI).
- RQ: Transport and time-correlation properties of an exactly computable 2D lattice gas. Method: equilibrium analysis, hydrodynamic derivation, Green–Kubo, numerics up to ~50 mean free flights.
- Findings: Navier–Stokes-type hydrodynamics with sound and vorticity-diffusion modes; correlation function decays exponentially, then as a power law.
- Limitations: the anisotropy of the square lattice is not specified in the abstract (documented in FRI87 §6 and TM90 §5.6).
- Connection: the square-lattice baseline that Universe24's cubic case most resembles, with nearest-neighbour moves on a hypercubic lattice.

**FHP86 — Frisch, Hasslacher & Pomeau 1986.** Basis: abstract (OpenAlex and OSTI records). The full text was blocked (APS 403 / Cloudflare).
- RQ: Can a Boolean lattice gas simulate Navier–Stokes? Method: deterministic lattice gas; the hexagonal lattice is not stated in the abstract (stated in FRI87 §2.2).
- Findings (abstract): "a class of deterministic lattice gases with discrete Boolean elements simulates the Navier-Stokes equation".
- The brief's claim that "lattice symmetry is insufficient for isotropy on the square lattice" is **not in the abstract**. It is verified in FRI87 (§1 and §6) and TM90 (§5.6), which should be cited for it.
- Connection: P3 origin paper.

**WOL86 — Wolfram 1986.** Basis: abstract (OSTI record 6652247 of the DOI).
- RQ: Continuum equations for CA fluids. Method: kinetic equations, Chapman–Enskog, Boltzmann approximation.
- Findings: slightly modified Navier–Stokes in 2D and 3D "with certain lattices"; transport coefficients; beyond-NS corrections.
- Limitations: which lattices qualify is not specified in the abstract.
- Connection: the coarse-graining pipeline (kinetic equation, then Chapman–Enskog) that Universe24 would need in order to turn P3 numerics into a statement about transport coefficients.

**DLF86 — d'Humières, Lallemand & Frisch 1986.** Basis: abstract (OpenAlex record of the DOI).
- RQ: Lattice-gas models for 3D Navier–Stokes. Method: two constructions.
- Findings: (i) cubic lattice with particle speeds 0, 1 and √2; (ii) 3D projection of a 4D FCHC model.
- Limitations: collision details and isotropy proofs not specified in the abstract (see FRI87 §6).
- Connection (P3): the same cubic lattice can reach isotropy only after adding √2 (face-diagonal) velocities or a hidden fourth dimension. Universe24's six face ports alone resemble the insufficient nearest-neighbour set, so its 48 internal channels must supply the missing structure if isotropy is to emerge.

**FRI87 — Frisch et al. 1987.** Basis: full text (Complex Systems PDF), §§1, 2.1–2.4 and 6.
- RQ: Systematic derivation of macrodynamics from Boolean microdynamics in D dimensions. Method: local equilibria, multiscale expansion, group-theoretic tensor isotropy.
- Findings: tensors up to rank 3 that are invariant under the lattice group are isotropic, but the rank-4 tensor in the momentum flux is not. For HPP, P_αβ "is not isotropic". "Three dimensional regular lattices do not have enough symmetry to ensure macroscopic isotropy", so 3D isotropy comes from the FCHC projection onto a cubic lattice. Spurious invariants (HPP line momenta; extra FHP head-on invariant) must be removed for hydrodynamics.
- Limitations: the analysis assumes the Boltzmann/low-Mach regime and the absence of spurious invariants. Galilean invariance fails (density-dependent factor).
- Connection: this is the direct test for P3. Compute the rank-4 moment tensor of Universe24's effective velocity set under its point group. Rotational discreteness does not wash out under coarse-graining ("rotational discreteness cannot go away under the macroscopic limit").

**HT91 — Hattori & Takesue 1991.** Basis: bibliographic data via Crossref; content **only from a secondary description** (CB08, arXiv:0807.3046, introduction and §2). The original was not accessible (ScienceDirect blocked; no OA copy).
- RQ: Characterize additive conserved quantities of lattice dynamical systems. Method (secondary): finitely many linear conditions; discrete current laws.
- Findings (secondary): "only a finite number of linear conditions are sufficient to find all the solutions" for additive conserved densities of given size; conditions are expressed as discrete continuity equations.
- Limitations: the dimension of applicability is not specified here (CB08 describes the result for one-dimensional CA).
- Connection (P2): gives the recipe "conserved density + local current" that a Universe24 momentum candidate must satisfy. Read the original before relying on it for 3D.

**PIV02 — Pivato 2002.** Basis: full text (arXiv v2), abstract, §§1–3 and the conclusion.
- RQ: Characterize conservation laws Σ g(b_x) for CA on any discrete abelian group X. Method: algebraic, periodic-configuration and ergodic characterizations; flux construction.
- Findings: equivalent characterizations and practical tests, valid for X = Z^D, including tests on periodic configurations. Real-valued laws can be read as K species of indestructible particles. All 1D CA with a given law can be constructed.
- Limitations: the displacement and flux representation "is inapplicable to the case X = Z^D, D ≥ 2" (open problem). The "hydrodynamics" of the conserved material is left open.
- Connection (P2/P1): directly frames vector-valued momentum candidates g: {0,1}^48 → Z³ on Z³ and gives testable conditions. The open "hydrodynamics" question is P1.

**BF98 — Boccara & Fukś 1998.** Basis: abstract (arXiv).
- RQ: Which 1D two-state CA conserve active-site number? Method: a necessary and sufficient condition.
- Findings: full enumeration for a given number of inputs; some rules mimic pseudo-random walkers with possibly non-Gaussian statistics (numerical evidence only).
- Limitations: 1D, two-state.
- Connection: number conservation, Universe24's proven invariant, does not by itself imply Gaussian (diffusive) spreading. This is relevant to interpreting P1 dispersal curves.

**THO16 — 't Hooft 2016.** Basis: abstract (arXiv:1405.1548 v3); book DOI via Crossref.
- RQ: Can QM be viewed as a tool for analysing deterministic CA-like systems? Method: classical models analysed with quantum techniques.
- Findings: argues for the interpretation; discusses Bell's theorem and superdeterminism, collapse, arrow of time, gravity (v3).
- Limitations and criticism: interpretive and programmatic. Relies on superdeterminism, which is widely contested; no specific lattice-isotropy results are specified in the abstract.
- Connection: BG only. It cannot support any Universe24 physics claim.

**BB94 — Bialynicki-Birula 1994.** Basis: abstract (arXiv:hep-th/9304070). The arXiv title differs from the journal title; both are listed.
- RQ: Can Dirac/Weyl dynamics be a local unitary CA on a cubic lattice? Method: nearest-neighbour QCA with two-component states; sum over histories.
- Findings: "Every local and unitary automaton on a cubic lattice, under some natural assumptions, leads in the continuum limit to the Weyl equation"; the Dirac QCA preserves chiral symmetry.
- Limitations: quantum (unitary, complex amplitudes), not Boolean or classical; "natural assumptions" not specified in the abstract.
- Connection (P3): a positive example of a Lorentz-invariant continuum limit from a cubic-lattice local rule. Contrast this with FRI87's negative result for classical rank-4 transport tensors.

**ANF14 — Arrighi, Nesme & Forets 2014.** Basis: abstract (arXiv).
- RQ: Does the Dirac quantum walk converge to the Dirac equation in all dimensions? Method: operator splitting, Trotter–Kato, Lax-type arguments.
- Findings: convergence at any time t, with observational discrepancy O(ε²).
- Limitations: free (non-interacting) particle; quantum.
- Connection (P3): a model for stating an emergence result rigorously, as an explicit error order in the lattice step.

**BDP16 — Bisio, D'Ariano & Perinotti 2016.** Basis: abstract (arXiv).
- RQ: Reconcile discreteness with special relativity. Method: identify inertial-frame changes with symmetries of the QCA dynamics.
- Findings: usual Lorentz group at low energy; nonlinear distortion at the Planck scale.
- Limitations: QCA (unitary) setting; the specific automaton is not specified in the abstract.
- Connection (P3): supplies an operational criterion: look for a symmetry group of the dynamics that acts like Lorentz on low-k modes, rather than expecting exact invariance.

**BBDPT15 — Bibeau-Delisle et al. 2015.** Basis: abstract (arXiv).
- RQ: What relativity does a Dirac QCA imply? Method: boost invariance of the 1D QCA dispersion relation.
- Findings: nonlinear Lorentz representation with an extra invariant at k = π/2; relative locality.
- Limitations: 1D only.
- Connection (P3): lattice-scale dispersion deviations are expected. Universe24 should measure its dispersion relation ω(k) along the cube axes, face diagonals and body diagonals.

**RW00 — Regge & Williams 2000.** Basis: abstract (arXiv and OpenAlex).
- RQ/method: review of discrete gravity (piecewise-linear spaces; 6j-symbol models).
- Findings: 3D state-sum models, 4D generalizations, relations to topological theories, consequences for edge-length formulations.
- Limitations: a review; no CA or transport content.
- Connection: BG. In Regge calculus the geometry itself (edge lengths) is the dynamical variable. Universe24 has a fixed lattice, so any "geometry" would have to be effective (as in BLSV04), not Regge-type.

**JAC95 — Jacobson 1995.** Basis: abstract (arXiv).
- RQ: Can Einstein's equation follow from thermodynamics? Method: δQ = T dS on local Rindler horizons with S ∝ area and Unruh T.
- Findings: Einstein equation as an equation of state.
- Limitations: assumes a Lorentzian manifold, Unruh temperature and area-entropy from the outset.
- Connection: BG. It lists the ingredients (local horizons, entropy ∝ area, energy flux) that an emergent-gravity claim for Universe24 would have to exhibit first. None are established (per the project README).

**BLSV04 — Barceló, Liberati, Sonego & Visser 2004.** Basis: abstract (arXiv and OpenAlex). The journal title says "analogue" and the arXiv title says "acoustic".
- RQ: What causal structure do analogue/acoustic spacetimes have? Method: effective-metric analysis with sonic points and horizons.
- Findings: Lorentzian causal structure exists without the Einstein equations; similarities to and differences from GR identified.
- Limitations: continuum fluids; no lattice.
- Connection: the realistic upper bound for Universe24. A transport medium might show an effective metric or light-cone for perturbations without any gravity dynamics.

**TE92 — Tassiulas & Ephremides 1992.** Basis: abstract (OpenAlex record of the DOI). The IEEE full text was not accessed.
- RQ: Stability and throughput-optimal scheduling in constrained queueing networks. Method: stability-region analysis.
- Findings: a policy whose stability region is a superset of every other policy's; region characterized; behaviour outside it studied.
- Limitations: the terms "backpressure" and "max-weight", and the queue-differential form, are **not specified in the abstract**. Verify in the full text before attributing them.
- Connection (P1): the theoretical benchmark for "load-aware" transport. Universe24's 3-of-4 gate is a local capacity feedback, so compare its dispersal to a queue-differential policy rather than only to free transport.

## Unverified — excluded

- **Durand, Formenti & Róka, number-conserving CA (decidability)**: seen only as a reference string in PIV02 (arXiv nlin.CG/0102035); identifier not resolved in this session. Excluded.
- **Boccara & Fukś, "Number-conserving cellular automaton rules", Fundamenta Informaticae (year given as 2000 in CB08 and as cited in PIV02)**: no DOI resolved. Excluded; BF98 is used instead.
- **Takesue, reversible CA and statistical mechanics / ergodic properties (PRL 1987; J. Stat. Phys. 56, 1989)**: seen only as references in CB08 and PIV02; not resolved. Excluded.
- **Hénon, "Viscosity of a lattice gas", Complex Systems 1 (1987) 763–789**: PDF opened, but the journal landing page was not checked. Excluded from the matrix.
- **Rothman & Zaleski (1997) and Chopard & Droz (1998) lattice-gas textbooks**: suggested only by a search-engine summary; not resolved. Excluded.
