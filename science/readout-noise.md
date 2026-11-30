# Calibrated readout errors

The paired circuit measures a product of signs. Even small sign error rates accumulate when that product spans a large batch. An incorrect parity report has a second effect because it selects the wrong Pauli basis for the remaining qubit. Both effects can be corrected in expectation under a calibrated stochastic model. The cost is increased shot variance.

## Readout model

The CNOTs, basis changes, and underlying projective measurements are ideal. For each measured pair, the apparatus reports the wrong parity bit with probability $`p\lt 1/2`$ after projecting onto the true parity sector. The basis choice on the other qubit uses the reported bit. The sign of that qubit's Pauli outcome is independently reported incorrectly with probability $`q\lt 1/2`$. These flips are independent across pairs and shots and of the underlying outcomes. This inverse-correction analysis also allows separate known rates on each pair, with a product of pair-specific contrasts. The [matching minimax result](noisy-pair-frontier.md) uses common pair rates.

Define the pair contrast $`\gamma=(1-2p)(1-2q)`$. For any single-qubit sign outside the pairs, allow its own independent reporting error. Coherent gate faults, altered measurement backaction, leakage, and correlated reporting errors are outside this model.

A restricted CNOT fault model gives the same observations. Suppose an otherwise ideal CNOT is followed by independent stochastic $`X_j`$ on its target and $`Z_i`$ on its control. The first fault flips the measured parity bit. The second flips either conditional sign. Both can be absorbed into the corresponding effective rate. Combining a fault of rate $`u`$ with an independent report flip of rate $`v`$ gives the rate $`u+v-2uv`$.

## Correcting the parity-dependent basis

After the CNOT on $`i,j`$, denote the true $`Z_j`$ bit by $`b`$, where $`0`$ is the positive outcome, and let $`\widetilde b`$ be its report. The correct sign observable on qubit $`i`$ is $`P_b`$, with $`P_0=Y_i`$ and $`P_1=X_i`$.

1. Draw an independent classical bit $`J`$ that is one with probability $`p`$.
2. Measure in basis $`P_{\widetilde b\oplus J}`$ and record the reported sign $`R\in\{-1,+1\}`$.
3. Use the signed score $`V=(-1)^J R/\gamma`$ for the pair.

In sector $`b`$, reporting the correct bit and leaving it unchanged contributes $`(1-p)^2P_b`$. An incorrect bit and a basis override give $`-p^2P_b`$. The two histories that select $`P_{1-b}`$ have equal probabilities and opposite score signs. The independent final-sign error multiplies the whole expectation by $`1-2q`$. After dividing by $`\gamma`$, the effective observable in sector $`b`$ is exactly $`P_b`$. Thus the expectation on an arbitrary pair equals that of the ideal $`C_iC_j`$ measurement. Moreover, $`V^2=\gamma^{-2}`$ on every outcome.

The correction uses one additional random bit per pair. It preserves the CNOT count, the single entangling layer with direct pair connectivity, and the local conditional basis round. The equality above is an observable identity. Independent reporting errors therefore allow products of these scores on an arbitrary joint input, including states with correlations across the pairs.

## Additive estimation

Draw the subset and make the pairs as in the ideal additive estimator. Replace each pair sign by $`V`$. On the optional singleton, let $`q_s\lt 1/2`$ be the sign error rate. Measure a uniformly chosen $`X`$ or $`Y`$ as before and multiply the reported sign by $`\sqrt{2}/(1-2q_s)`$. The score is unbiased for the same subset expectation. Its magnitude is at most

```math
R_{\max}=\frac{\sqrt{2}}{1-2q_s}\gamma^{-\lfloor n/2\rfloor}.
```

Hoeffding's inequality gives a sufficient shot count of $`O(R_{\max}^2 a^{-2}\log(1/\delta))`$ for additive error $`a`$. At small rates, the factor from the pair correction is $`\exp(O(n(p+q)))`$. In particular, dimension-independent additive shot scaling survives if $`n(p+q)`$ is bounded and the singleton contrast stays bounded away from zero. The [noisy pair frontier](noisy-pair-frontier.md) gives the minimax additive cost at fixed accuracy and confidence. It uses random matching and a bounded parity-weight score. The calculation here also supplies the inverse correction needed for the relative-infidelity estimator below.

## Relative infidelity

Use the [even-subset estimator](high-fidelity.md#estimator) with corrected pair scores. Suppose each orientation sign on the withheld subset $`A`$ is also independently flipped with known probability $`q_o\lt 1/2`$. Its mean on a positive orientation changes from $`1/\sqrt{2}`$ to $`\lambda_o=(1-2q_o)/\sqrt{2}`$. Using the corresponding binomial-majority error $`\alpha`$ preserves the orientation argument with $`\alpha\leq\exp(-k\lambda_o^2/2)`$. Choose $`k`$ and $`n`$ so that $`\alpha\leq\min(e_0,r/8)`$ and $`n\geq16k/r`$.

Write $`L=n-k`$ and $`m=|S|/2`$ for the number of pairs in the uniformly sampled even subset $`S`$. Let $`W`$ denote the score using ideal parity signs and the calibrated orientation readout. Let $`W_{\mathrm{corr}}`$ denote the corresponding corrected score. They have the same mean. Conditional on the sampled $`A,S`$ and the majority decision $`G`$, their squares are respectively $`G`$ and $`G\gamma^{-2m}`$. Because $`S`$ is sampled independently of $`G`$ given $`A`$ and has the same size law for all $`A`$,

```math
\begin{aligned}
\mathrm{Var}(W_{\mathrm{corr}})
&=\mathrm{Var}(W)+\mathbb E[G]\,\bigl(A_L(\gamma)-1\bigr),\\
A_L(\gamma)
&=\mathbb E_{S}\,\gamma^{-|S|}\\
&=\frac{(1+\gamma^{-1})^L+(1-\gamma^{-1})^L}{2^L}.
\end{aligned}
```

The expression for $`A_L`$ follows by taking the even terms in the binomial expansion, for $`L\geq1`$. Hence the variance is at most $`2(e+\alpha)+A_L(\gamma)-1`$ and each score has magnitude at most $`R=\gamma^{-\lfloor L/2\rfloor}`$. Bernstein's inequality shows that it is sufficient to use

```math
N=O\!\left(\left[\frac{e_0+A_L(\gamma)-1}{r^2 e_0^2}
+\frac{R}{r e_0}\right]\log\frac{1}{\delta}\right)
```

shots for relative error $`r`$ with confidence $`1-\delta`$. The mean correction removes the readout bias at the stated calibrated rates. The orientation and finite-batch bias from the ideal estimator still applies.

For small rates with $`L(p+q)=O(1)`$, the binomial expression yields $`A_L(\gamma)-1=O(L(p+q))`$ and $`R=O(1)`$. To see the first bound, use $`A_L(\gamma)\leq\gamma^{-2\lfloor L/2\rfloor}\leq\exp(O(L(p+q)))`$. The sufficient count simplifies to

```math
N=O\!\left(\frac{e_0+L(p+q)}{r^2 e_0^2}\log\frac{1}{\delta}\right).
```

The inverse-infidelity scaling is therefore preserved when $`L(p+q)=O(e_0)`$. The same noise term also imposes a variance cost on this estimator. At small cumulative rates, convexity gives $`A_L(\gamma)-1\geq\mathbb E|S|\log(1/\gamma)=\tfrac{L}{2}\log(1/\gamma)`$ for $`L\geq2`$. Also $`\mathbb E[G]\geq(1-e)(1-\alpha)`$, since the orientation effects are diagonal and the target is accepted with probability $`1-\alpha`$. The exact variance increment is consequently of order $`L(p+q)`$ in this regime. This quantifies a measurement requirement for the stated relative-precision estimator without a claim about best possible performance under more general measurements.

For example, take $`n=2048`$, $`e_0=10^{-3}`$, $`r=1/4`$, and ideal orientation reporting. Then $`k=29`$ satisfies the stated orientation and width conditions. Rates $`p=q=10^{-7}`$ give a variance factor $`A_L(\gamma)-1\approx4.04\times10^{-4}`$. At $`p=q=10^{-5}`$, it rises to about $`4.12\times10^{-2}`$. These numbers use the calibrated model above and illustrate its sensitivity to the per-pair error rate.

### Calibration precision

If the override coin and score division use nominal rates $`\widehat p,\widehat q`$, let $`O=C_iC_j`$ and let $`O_{\mathrm{wrong}}`$ denote the observable obtained by reading $`P_{1-b}`$ on both parity sectors. The effective score observable is

```math
\widetilde O=\frac{1-2q}{1-2\widehat q}
\left[O+\frac{p-\widehat p}{1-2\widehat p}(O_{\mathrm{wrong}}-O)\right].
```

This follows because the signed weights of the correct and incorrect basis histories are $`1-p-\widehat p`$ and $`p-\widehat p`$. Taking operator norms bounds the per-pair error by

```math
\xi=\frac{2|q-\widehat q|}{1-2\widehat q}
+\frac{2(1-2q)|p-\widehat p|}{(1-2\widehat q)(1-2\widehat p)}.
```

For a product of $`m`$ such observables, a telescoping expansion bounds the absolute expectation error by $`(1+\xi)^m-1`$. This also bounds an orientation-gated score under exact orientation calibration. When $`m\xi`$ is small and contrasts remain bounded away from zero, the systematic error is $`O(m\xi)`$. To allocate a fixed fraction of relative tolerance $`r e_0`$ to calibration bias, use a sufficiently small constant times $`r e_0/m`$ as the uniform tolerance for the pair-rate estimates. The stated shot bounds condition on known calibration parameters. Independent runs used to determine those parameters are a separate cost.
