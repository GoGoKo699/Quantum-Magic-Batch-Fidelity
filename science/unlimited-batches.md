# Can unlimited batches save detector reports?

[Overview](../README.md) · [Starting result](report-depth.md) · [Finite check](../verification/check_unlimited_batches.py)

## Unlimited attempts

Keep the [terminal readout experiment](report-depth.md) at fixed tolerance, confidence and detector flip probability. Allow an almost surely terminating classical adaptive sequence of any number of fresh batches, charging the total report count. At 1 ≤ D ≤ log₂ n the minimum expected count on the perfect source is still Θ(n log n / D). The bounded-batch construction supplies the upper bound. The original fixed-batch converse has an additive error per shot and cannot simply be summed over this larger class.

## Charging every distance to an actual report

Use squared Hellinger distance H²(P,Q) = 1−Σ√(PQ). At one history use the [common table](report-depth.md) and truncate at K = floor(log n/(2 log A)), where A > 1 is the single-bit likelihood second moment there. A shot with m reports has truncation probability at most (2D+1)m/[n(K+1)]. This bounds squared Hellinger distance to the truncated experiment by coupling.

In the truncated table at most (2D+1)m masks are nonempty, by counting report incidences. Only those rows can contribute to the chi-square sum and each meets at most 4D+1 others counting itself. Thus chi-square against the perfect experiment is at most

```math
(2D+1)m(4D+1)A^K/n^2.
```

This also holds after averaging over the common table and forgetting it by data processing. Squared Hellinger distance is bounded by chi-square. The triangle inequality for H and A^K ≤ √n now give the per-history bound

```math
H^2\le \frac{C Dm}{n\log n}.
```

In particular an empty shot contributes exactly zero. If settings are randomized, include their common draw in the history.

## Why only the perfect-source expectation is needed

Let P denote the perfect transcript law and Q the fresh random single-defect alternative. Stop additionally on the first prefix with likelihood ratio Q/P outside [1/4,4], or after a deterministic horizon. Detector noise gives common support. For a finite stopped tree the squared Hellinger distance equals the sum over continuing histories u of

```math
\sqrt{P(u)Q(u)}\,H^2(P(\mathrm{next}\mid u),Q(\mathrm{next}\mid u)).
```

Expand the difference between parent affinity and the sum of child affinities and telescope. Integrate over private seeds if necessary. While continuing, the prefactor is at most 2P(u). The stopped distance squared is therefore bounded by 2CD times the expected total perfect-source reports divided by n log n.

On a crossing leaf the squared difference of the two probability square roots is at least one fifth of their sum of probabilities, since the ratio is at least four or at most one quarter. Hence the sum of crossing probabilities is at most ten times the stopped squared distance. On noncrossing leaves total variation is at most √2 times the stopped distance. Any continuation after crossing can increase the distinguishability by at most the sum of crossing probabilities. Send the horizon to infinity using almost sure termination. A fidelity estimate at fixed error below one half and failure below one half must distinguish the two inputs with constant advantage. The report lower bound follows. No uncharged noiseless quantum signal may cross from one shot to the next.
