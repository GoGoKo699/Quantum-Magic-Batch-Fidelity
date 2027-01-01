# Reproduce the checks

Run the following from the repository root with Python 3.10 or newer. The script uses only the standard library.

```sh
python3 -B verification/check_magic_batch.py
```

```text
Paired measurement and additive projector: 62 subset cases passed.
Adaptive local-Pauli transcripts: 16 policy and input cases passed.
High-fidelity score: 205 sign-weight and withheld-size cases passed.
Fixed-basis matching: 35 width and sign-weight cases passed.
Calibrated report noise: 41 observable and moment cases passed.
Line routing: 510 subsets and 87380 basis-state actions passed.
```

- **Paired measurement.** Compares the two effective measurement operators entry by entry with the spectral projectors of the two-site observable. It also checks the single-site effects and the full additive estimator operator for every subset on one through five sites. Comparing operator entries includes off-diagonal terms that affect coherent inputs.
- **Local Pauli readout.** Enumerates both adaptive Born-rule transcripts and the classical noisy-word simulator for all three-site magic-basis words under two policies. The policies exercise basis and site selection from earlier outcomes, repeated measurement, and early stopping.
- **High-fidelity score.** Enumerates the distribution of the held-out sites and the even-subset signs for batch sizes two through ten. For each sign weight and odd held-out size it checks the two constant-sign scores, the mixed-sign leakage bound, and the score's second-moment inequality.
- **Fixed-basis matching.** Checks the effective observable of the pair score with preselected bases and enumerates perfect matchings of even widths through ten. The check compares the count of matchings that never cross between sign groups with the formula in the relative-infidelity argument.
- **Calibrated reporting noise.** Enumerates the true parity branches, report flips, and basis overrides at matched and mismatched calibrations. It checks the effective pair operator and the even-subset average of the second-moment factor.
- **Line routing.** Enumerates all selected subsets and computational-basis inputs through eight sites. It compares the nearest-neighbor routed circuit with the direct disjoint CNOTs after relabeling wires and checks the gate-count and selected-gap tail bounds. All the routed gates are phase-free basis permutations, so the comparison checks their coherent action on these instances.

The floating-point comparisons use an absolute tolerance of `1e-12`. These finite checks complement the [measurement](../science/circuit.md), [access equivalence](../science/local-pauli.md), [high-fidelity](../science/high-fidelity.md), [routing](../science/connectivity.md), and [reporting noise](../science/readout-noise.md) arguments.

## Terminal fidelity on a line

Run the standard-library [terminal line verifier](check_terminal_line.py) from the repository root.

```sh
python3 -B verification/check_terminal_line.py
```

The verifier checks the Heisenberg pullback of every product of the decoded signs for each subset and readout setting on one through seven sites. Exact Pauli arithmetic checks the signs and the initialization of the auxiliary ports. A separate integer calculation checks the score for every relative-sign sector for selected widths through ten, including singleton and empty subsets. The [terminal line proof](../science/terminal-line-fidelity.md) gives the circuit identity and copy bound at arbitrary width.

## Noisy pair frontier

The [noisy pair verifier](check_noisy_pair_frontier.py) uses NumPy and SciPy. The checked environment was Python 3.12.14, NumPy 2.3.5, and SciPy 1.17.0. Run from the repository root after installing those dependencies.

```sh
python3 -B verification/check_noisy_pair_frontier.py
```

```text
Full pair-record simulation: 3780 cases, worst residual 2.22e-16.
Noisy CNOT parity law: 20 product magic input and rate cases.
Matching bias: 114 exact cases. Full score LP: 456 conditional means.
Dimension-uniform lower construction: 15 weight-channel tail and mass cases.
```

The check enumerates commuting Pauli pairs with the second basis conditioned on the first report. It tests both one-sided and two-sided report noise, the stochastic factorization, and the first-report marginal used when deferring a basis choice. Conditional parity laws for the CNOT receiver are checked on all four latent product states. For widths three through fourteen, the verifier enumerates matching histograms and solves the score program with the HiGHS linear solver. It checks the bias for each latent weight after matching, orientation, and report noise. Cases up to width 512 verify the signed hard pair, its output coefficient tail, and the separation at weight zero. The floating-point tolerance is `1e-10`. The [proof](../science/noisy-pair-frontier.md) establishes the arbitrary-width claim.

## Report count and cross-site depth

Run the [report-depth verifier](check_report_depth.py) with Python 3.10 or newer and the standard library.

```sh
python3 -B verification/check_report_depth.py
```

```text
Detector mixtures: 72 truncated cases and exact overlap controls.
Correlated labels and fresh versus persistent defects passed.
Packet routing: 64 depth budgets passed.
Block coding: 512 exact decodes, 3 sufficient lengths and report floor passed.
```

The verifier enumerates noisy words directly, then compares their divergence to the mask-intersection formula on uneven layouts. Four disjoint single-bit shifts at noise $`1/10`$ give chi-squared divergence $`16/9`$. Making all shifts coincide gives $`64/9`$. A correlated two-bit example checks the effect of hiding the common table. A separate adaptive two-shot example detects accidentally reusing a single defect location across independent preparations.

The routing check propagates independent wire labels through the three CNOTs of each SWAP. It verifies the order and clearance of the packets for 64 depth budgets. A small binary code of length six and dimension three checks all eight messages and all 64 flip patterns with deterministic tie breaking. This code tests the circuit logic. The asymptotic construction chooses larger distances and lengths. Floating-point checks evaluate the two sufficient length bounds and the 65,536-site lower-bound example in the [report-count proof](../science/report-depth.md). These checks provide no estimate of gate imperfections or experimental timing.

## Unlimited batches

[Proof](../science/unlimited-batches.md) · [Script](check_unlimited_batches.py)

Enumerates an adaptive binary tree to depth eight. It checks the affinity identity and the crossing charge, not the Clifford construction.

Run with Python 3.11 or later at the repository root, keeping assertions enabled.

```bash
python3 verification/check_unlimited_batches.py
```

Expected output follows.

```text
Stopped affinity and crossing bound passed
```

## How many reports are needed at large depth?

[Proof](../science/deep-readout.md)

Run `python3 verification/check_deep_readout.py` from the repository root using Python 3.10 or later. The test computes the full noisy terminal likelihood for short examples, verifies the overlap formula for repeated masks and checks the depth-dependent truncation order. The final line is `OK`. The finite test illustrates the argument. The general guarantee follows from the proof.
