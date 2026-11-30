# What single-qubit Pauli readout can learn

Let $`C=(X+Y)/\sqrt{2}`$ and $`\lvert T_+\rangle,\lvert T_-\rangle`$ be its eigenstates with eigenvalues $`+1,-1`$. A shot receives one fresh batch of $`n`$ qubits in the same unknown density matrix $`\rho`$. A bit string $`x`$ labels the product of the corresponding $`C`$ eigenstates, with $`x_i=0`$ for the positive eigenvalue. Write $`p_\rho(x)=\langle T_x\rvert\rho\lvert T_x\rangle`$. The global batch fidelity to $`\lvert T_+\rangle^{\otimes n}`$ is $`F=p_\rho(0^n)`$.

The single-qubit Pauli model permits one-qubit Clifford gates, ideal projective measurements of $`X,Y,Z`$ with either retained or discarded qubits, classical randomness, and arbitrary classical processing and feed-forward within and between batches. The experimenter may choose the sites, bases, order, and stopping rules from the full prior record, and may remeasure a retained qubit. The quantum operations act on one qubit at a time. A Pauli string may be read by multiplying individual outcomes. A nondemolition joint parity check, interqubit gate, or arbitrary measurement axis lies outside this model. In particular, a trusted direct measurement of $`C`$ would return a perfectly informative bit at each site.

## Exact equivalence for minimax estimation

In the classical experiment a new string $`x`$ is drawn from an arbitrary unknown distribution $`p`$ on $`\{0,1\}^n`$ in each shot. Every bit independently flips with probability

```math
\eta=\frac{1-1/\sqrt{2}}{2}.
```

Only the resulting string $`y`$ is observed. Estimating $`p(0^n)`$ from those strings and estimating $`F`$ by single-qubit Pauli readout have identical minimax risk at every finite batch count for any loss depending only on the scalar estimate and the true scalar. In particular, their sample complexities match for the same additive tolerance and failure probability. The claim concerns the minimax problem. Different quantum states with the same diagonal can give different transcripts under a chosen Pauli protocol.

### Obtain a classical sample from an arbitrary quantum batch

Independently choose $`X`$ or $`Y`$ with probability $`1/2`$ at each site, encode the outcome sign as $`(-1)^{y_i}`$, and retain only the sign bits for inference. The effective effect for one reported sign bit $`b`$ is

```math
E_b=\frac{I+(-1)^bX}{4}+\frac{I+(-1)^bY}{4}
   =\frac{I+(-1)^b C/\sqrt{2}}{2}.
```

On a local $`C`$ eigenstate indexed by $`x_i`$, the probability of $`b=x_i`$ is $`1-\eta`$ and that of $`b\ne x_i`$ is $`\eta`$. The effects on different sites tensor because the basis choices are independent. They are diagonal in the product $`C`$ basis, so even for a coherent or entangled $`\rho`$ the string law is

```math
\Pr[Y=y]=\sum_{x\in\{0,1\}^n}p_\rho(x)
    \prod_{i=1}^{n}\big[(1-\eta)\mathbf{1}_{y_i=x_i}+\eta\mathbf{1}_{y_i\ne x_i}\big].
```

This uses $`n`$ single-qubit Pauli readouts and $`n`$ independent basis coins per batch. Any classical estimator for the noisy strings now gives a quantum estimator with the same risk, because every $`p_\rho`$ is a valid classical distribution.

### Simulate every local Pauli transcript on the hardest subfamily

For each distribution $`p`$, choose the diagonal state

```math
\rho_p=\sum_x p(x)\lvert T_x\rangle\langle T_x\rvert.
```

To simulate a quantum procedure on $`\rho_p`$, take one noisy string $`y`$ per requested batch and independently draw the procedure's classical randomness. Conditional on a latent $`x`$, the quantum state is a product. Before its first measurement, a site's earlier one-qubit Clifford gates can be absorbed into its measurement basis, giving a signed $`X,Y,Z`$ in the original frame. If the first basis is $`X`$ or $`Y`$, use the assigned $`y_i`$ for the sign and reverse the sign for a negative basis. If it is $`Z`$, use an independent fair bit because both $`C`$ eigenstates have zero $`Z`$ expectation.

A retained site's state after its first projective measurement is known from that basis and outcome. All later operations on it can be sampled classically from this known state. Discarded sites have no later quantum operations. Conditional on $`x`$, unread $`y_i`$ and new simulation coins have the same independent laws as the corresponding unused local measurement randomness. Therefore the simulation matches the conditional law at every step even when the next operation depends on the record. Averaging over $`x`$ gives the exact joint transcript distribution. The simulation continues across batches with independent noisy strings, and it retains the protocol's classical estimate and stopping rule.

The local Pauli minimax risk over arbitrary $`\rho`$ is at least its worst risk over the subfamily $`\rho_p`$. Every protocol on that subfamily is reproduced by a classical procedure, which proves the reverse minimax inequality.

## Sharp batch complexity at fixed accuracy

The flip rate $`\eta`$ is fixed and strictly between zero and one half. The noisy population recovery theorem of Polyanskiy, Suresh and Wu applies directly to the mass at $`0^n`$. Their noise parameter is $`\eta(1-\eta)/(1-2\eta)^2=1/4`$ here. At any fixed sufficiently small positive additive tolerance $`a`$ and fixed failure probability $`b\in(0,1/2)`$, the local Pauli batch complexity as $`n\to\infty`$ is

```math
N_{\mathrm{local}}(n,a,b)=\exp\!\big(\Theta(n^{1/3})\big).
```

To transfer their mean-square formulation, choose an $`n`$-independent root-mean-square tolerance below $`a\sqrt b`$ for the upper bound and use Markov's inequality. For the lower bound, clip a proposed estimator to $`[0,1]`$ and amplify its fixed success probability by taking the median of an $`n`$-independent number of independent runs. With amplified failure at most $`a^2`$, the resulting mean squared error is at most $`2a^2`$ and falls within the theorem's small-tolerance regime. The direct high-confidence lower bound of De, O’Donnell and Servedio also applies to a single mass. [Polyanskiy, Suresh and Wu, Theorem 3](https://proceedings.mlr.press/v65/polyanskiy17a/polyanskiy17a.pdf) · [De, O’Donnell and Servedio, Theorem 1.1 and Section 2.1](https://www.theoryofcomputing.org/articles/v016a006/)

The exact equivalence transfers classical upper bounds as well. For example, let $`\Phi_{wj}`$ be the probability that the noisy string has Hamming weight $`w`$ when its original Hamming weight is $`j`$. The conditional weight law is the convolution of independent binomials $`\mathrm{Bin}(j,1-\eta)`$ and $`\mathrm{Bin}(n-j,\eta)`$. One may solve the classical linear program for a vector $`g`$ of length $`n+1`$ minimizing $`\lVert g\rVert_\infty`$ subject to $`\lVert\Phi^\top g-e_0\rVert_\infty\le a/2`$, where $`e_0`$ is the coordinate vector of weight zero. Averaging $`g(\lvert Y\rvert)`$ over batches incurs bias at most $`a/2`$, with the other half of the error budget controlled by concentration. This estimator uses the full local string through its Hamming weight. The matching lower bound applies even to algorithms that keep every bit and basis choice and adapt all subsequent measurements. [Polyanskiy, Suresh and Wu, Equations (8) and (13)](https://proceedings.mlr.press/v65/polyanskiy17a/polyanskiy17a.pdf)

On hardware with directly connected pairs, the [paired readout](circuit.md) achieves $`O(a^{-2}\log(1/b))`$ batches with one entangling layer. This separates the measurement models on a common estimation task. Both statements allow unrestricted correlations within a batch and require independent repetitions of the same batch state.
