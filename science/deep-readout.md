# How many reports are needed at large depth?

Keep the [line geometry, clean local auxiliaries and terminal detector noise](report-depth.md), with one change. Permit arbitrary ideal unitary gates, with disjoint neighboring two-qubit gates per cross-site layer. For fixed additive tolerance and failure probability strictly between zero and one half, fixed independent report flips q in (0,1/2), and any 1 ≤ D ≤ n, the optimal number of reports has order

```math
\Theta\left(\frac nD\ln(1+n/D)\right).
```

The lower bound uses expected reports on the perfect input and permits arbitrarily many fresh independent batches, with almost sure termination and only classical records between batches. The upper bound uses a hard report cap and bounded batches. For larger than logarithmic depths the upper construction uses non-Clifford processing. The [original Clifford result](report-depth.md) remains a separate guarantee.

## Measure a whole block in one bit

Partition the line into J contiguous blocks of length at most D, with J = ceil(n/D). Gather each block's qubits at its left endpoint by moving every packet left one edge per layer. Intermediate sites use separate receiving and sending wires, with a fresh empty wire to receive each arrival. Local swaps place the received qubit in the outgoing register for the next step. This costs at most D−1 layers and O(nD) two-qubit swaps overall. Allowing a constant gate decomposition of each swap instead only changes the block length by a constant factor.

At each collecting site rotate the product target to the all-zero string. Coherently compute a zero-string indicator into a clean bit with a reversible AND tree and retain the data. Copy the indicator in the computational basis into O(log(1+J)) clean terminal wires. The ideal flags have precisely the joint distribution of the commuting block target projections, even on entangled input, since the data are retained. The probability all flags pass is therefore the desired global fidelity. This uses single-qubit basis rotations and O(n) total reversible Boolean gates before copying.

Decode each repeated indicator by majority. Choose the repetition length so that the Hoeffding error per block is below half the fixed tolerance divided by J. A union bound controls the bias of the all-pass frequency. A constant number of independent batches controls sampling error. No intermediate readout is needed.

## A lower bound at every depth

Write R = n/D ≥ 1 and A = 1+(1−2q)²/(q(1−q)). Use the [common table](report-depth.md#a-common-table-of-ideal-outcomes) for the perfect input and a fresh uniformly located Z defect. Conditional on any prior history, with m reports the i-th defect flips a subset of the report cone of radius D around i. Each report belongs to at most 2D+1 cones and a cone intersects at most 4D+1 cones including itself.

Replace masks on cones of size greater than K = floor(ln R/(2 ln A)) by zero. The change in squared Hellinger distance from the original defect law to the truncated law is bounded by coupling, at most

```math
\frac{(2D+1)m}{n(K+1)}=O_q\left(\frac{m}{R\ln(1+R)}\right).
```

The chi-square divergence of the truncated defect law from the perfect law is at most

```math
\frac{(2D+1)m(4D+1)A^K}{n^2}
=O\left(\frac m{R^{3/2}}\right).
```

Indeed there are at most (2D+1)m nonempty masks and only overlapping pairs contribute. The common table is averaged with identical weights and then forgotten, which cannot enlarge this bound. Squared Hellinger distance is bounded by chi-square. The triangle inequality on unsquared distances and ln(1+R) = O(√R) give a per-shot squared bound O(m/(R ln(1+R))). This remains valid at K = 0 and m = 0.

Apply the [stopped likelihood argument](unlimited-batches.md#why-only-the-perfect-source-expectation-is-needed) with this per-history coefficient. Until the transcript likelihood leaves [1/4,4] the Hellinger telescoping weight is at most twice the perfect probability, and the crossing probability under either law is controlled by stopped squared distance. Thus expected reports little-o of R ln(1+R) would force vanishing testing advantage. The two fidelities are one and zero, so the required estimation guarantee gives a constant lower bound on advantage. The argument charges all local redundancy. It does not assume ideal labels are independent.

## Check the example

Run `python3 verification/check_deep_readout.py` from the repository root using Python 3.10 or later. The test computes the full noisy terminal likelihood for short examples, verifies the overlap formula for repeated masks and checks the depth-dependent truncation order. The final line is `OK`. The finite test illustrates the argument. The general guarantee follows from the proof.

[Overview](../README.md) · [Worked example](../learning/WATROUS_BRIDGE.md#deep-readout) · [Code](../verification/check_deep_readout.py)
