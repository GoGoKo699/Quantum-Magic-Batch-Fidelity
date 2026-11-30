# Pair-local fidelity readout

Let $`C=(X+Y)/\sqrt{2}`$ and let $`\lvert T_+\rangle=(\lvert0\rangle+e^{i\pi/4}\lvert1\rangle)/\sqrt{2}`$ be its positive eigenstate. Each shot consumes a fresh copy of the same $`n`$-qubit state $`\rho`$. The target is its global overlap with the pure product state.

```math
F=\operatorname{Tr}\!\left[\rho\left(\frac{I+C}{2}\right)^{\otimes n}\right].
```

The state $`\rho`$ can have arbitrary correlations and coherences among its qubits. The method uses trusted ideal CNOTs and single-qubit Pauli readout, with a classical choice of one measurement basis per pair. See [line connectivity](connectivity.md) when directly coupled pairs are unavailable.

## Read one equatorial pair

Write $`Q_+=(I+Z)/2`$ and $`Q_-=(I-Z)/2`$. For control $`i`$ and target $`j`$, let $`U`$ be CNOT from $`i`$ to $`j`$. The Pauli operators below place the control first.

```math
U(C\otimes C)U^\dagger
=\tfrac12\bigl(X\otimes I-X\otimes Z+Y\otimes I+Y\otimes Z\bigr)
=Y\otimes Q_+ + X\otimes Q_-.
```

Apply $`U`$, then measure $`Z`$ on the target. For target outcome $`+1`$, measure $`Y`$ on the control. For target outcome $`-1`$, measure $`X`$ on the control. Return the control sign. The target sign selects the basis. The two effects for the returned sign $`w\in\{+1,-1\}`$ in the original input frame are

```math
U^\dagger\left[\frac{I+wY}{2}\otimes Q_+
+\frac{I+wX}{2}\otimes Q_-\right]U
=\frac{I+w\,C\otimes C}{2}.
```

Thus the returned sign is the result of a projective measurement of $`C\otimes C`$ as far as the outcome distribution is concerned. The physical sequence reads both qubits destructively. The effect identity holds as an operator, so it also fixes all joint coarse outcome probabilities across disjoint pairs on entangled data.

## Estimate the global overlap

For a subset $`S\subseteq\{1,\ldots,n\}`$, let $`C_S`$ act as $`C`$ on $`S`$ and as the identity elsewhere. The expansion of the target projector gives

```math
F=2^{-n}\sum_{S\subseteq\{1,\ldots,n\}}\operatorname{Tr}(\rho C_S).
```

1. Draw a uniform subset $`S`$ using one independent fair bit per site. Pair its sites in increasing order. Keep the last site as a singleton if $`\lvert S\rvert`$ is odd.
2. Run all pair CNOTs in parallel when those couplings are available. Measure all targets in $`Z`$ and then measure the controls in their selected bases.
3. For a singleton, independently choose $`X`$ or $`Y`$ with equal probability. Multiply its sign by $`\sqrt{2}`$. Multiply every pair sign and the singleton factor, when present, to obtain the shot score $`W`$. An empty subset yields $`W=1`$.

The singleton's effect-weighted mean is $`(X+Y)/\sqrt2=C`$. For fixed $`S`$, tensoring the score observables on their disjoint supports gives

```math
\mathbb E[W\mid S]=\operatorname{Tr}(\rho C_S),\qquad
\mathbb E W=F,\qquad |W|\le\sqrt{2}.
```

Tensoring the readout observables is valid on any joint state. Independence is required across fresh batches for concentration. Let $`0\lt a\lt 1`$ be the additive tolerance and $`0\lt b\lt 1`$ the allowed failure probability. Average $`N`$ independent scores, then clip the estimate to $`[0,1]`$. Hoeffding's inequality gives

```math
\Pr\bigl(|\widehat F-F|\gt a\bigr)
\le 2\exp(-Na^2/4),
\qquad N\ge \left\lceil 4a^{-2}\log(2/b)\right\rceil
\quad\text{suffices}.
```

For comparison, the $`a^{-2}\log(1/b)`$ order is also necessary for unrestricted measurements at $`0\lt a\le 1/8`$ and $`0\lt b\le 1/4`$. Take commuting mixtures of the target and one orthogonal pure state, with target weights $`1/2-2a`$ and $`1/2+2a`$. Estimating either fidelity to error $`a`$ with failure probability at most $`b`$ distinguishes the two mixtures. Measuring in their common eigenbasis yields Bernoulli samples, from which any measurement transcript on these commuting inputs can be simulated, even for a joint measurement on all $`N`$ copies. The Bernoulli relative entropy per sample is $`O(a^2)`$ by the chi-square upper bound. The output decision has relative entropy at least $`(1-2b)\log[(1-b)/b]`$, giving the stated order by data processing.

## Ideal resource accounting

| Resource | Per batch |
| --- | --- |
| Supplied input | One fresh $`n`$-qubit state, with arbitrary internal correlations |
| Initialized quantum work | Zero extra qubits |
| Entangling gates | Exactly $`\lfloor \lvert S\rvert/2\rfloor`$ CNOTs in one two-qubit layer with direct pair couplings |
| Local readout | Exactly $`\lvert S\rvert`$ Pauli measurements |
| Feedforward | One basis selection per pair, in one round after the parallel target readout |
| Local basis changes | At most one single-qubit Hadamard and one phase gate per measured site if measurement is native in $`Z`$ |
| Randomness and processing | $`n`$ subset bits and at most one singleton basis bit. A linear scan pairs the sites, and multiplying the signs uses $`O(n)`$ classical work |
| Persistent state across batches | Classical running counts. No quantum state is retained |

The scores belong to $`\{1,-1,\sqrt2,-\sqrt2\}`$, so two integer accumulators suffice until the final division and square-root evaluation. An empty-subset draw can be handled classically. Counting it as a supplied batch keeps the stated guarantee. Read [local Pauli readout](local-pauli.md) for the comparison with circuits using only single-qubit projective Pauli measurements.
