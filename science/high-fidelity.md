# Relative infidelity and batch size

Let $`C=(X+Y)/\sqrt{2}`$ and let $`\lvert T_+\rangle`$ and $`\lvert T_-\rangle`$ be its positive and negative eigenstates. Each shot supplies one fresh copy of an arbitrary $`n`$-qubit state $`\rho`$. The batch infidelity is $`e=1-\langle T_+^{\otimes n}|\rho|T_+^{\otimes n}\rangle`$. Assume that $`e_0\leq e\leq 2e_0`$ with known $`0\lt e_0\leq 1/4`$. For desired relative error $`r`$ and failure probability $`\delta`$, the goal is $`\Pr[|\widehat e-e|\leq r e]\geq 1-\delta`$.

The protocol uses $`O(r^{-2}e_0^{-1}\log(1/\delta))`$ shots when the batch size exceeds a sufficiently large constant times $`r^{-1}\log(1/(r e_0))`$. For any fixed batch size, the worst-case cost is instead quadratic in $`1/e_0`$ when each shot uses stabilizer operations on a single batch. The logarithmic width scale separates these two regimes up to constants at fixed relative precision.

## Pair parity and orientation

On an ordered pair $`i,j`$, a CNOT from $`i`$ to $`j`$ sends the pair observable to

```math
\operatorname{CNOT}_{i\to j}(C_iC_j)\operatorname{CNOT}_{i\to j}^{\dagger}
=Y_i\frac{I+Z_j}{2}+X_i\frac{I-Z_j}{2}.
```

Read $`Z_j`$, then read $`Y_i`$ on the positive branch and $`X_i`$ on the negative branch. The final sign is a projective measurement of $`C_iC_j`$ after discarding the branch bit. Products of disjoint pair signs therefore give an exact measurement of $`C_S=\prod_{i\in S}C_i`$ for any even subset $`S`$.

An even parity cannot distinguish the all-positive and all-negative strings in the product $`C`$ basis. A majority on a separate, randomly chosen set of sites supplies that orientation. Independently sampling $`X`$ or $`Y`$ with equal probability and retaining only the readout sign gives the effects

```math
E_{\pm}=\frac{I\pm C/\sqrt{2}}{2}.
```

On a single eigenstate of $`C`$, this readout flips the eigenvalue with probability $`(1-1/\sqrt{2})/2`$.

## Estimator

1. Draw a uniform $`k`$-element subset $`A`$, where $`k`$ is odd, and write $`B=[n]\setminus A`$. On $`A`$, perform the orientation readouts above. Set $`G=1`$ if the signs have a positive majority and $`G=0`$ otherwise.
2. Independently draw a uniform even subset $`S\subseteq B`$ by sampling all but one membership bit and using the last bit to make the cardinality even. Pair the selected sites. Multiply the pair signs to obtain $`Y\in\{-1,+1\}`$, with $`Y=1`$ if $`S`$ is empty.
3. Record $`W=G Y`$. Repeat on fresh batches. Let $`\alpha`$ be the probability that the orientation readout rejects the all-positive string on $`A`$. Return $`1-\overline W/(1-\alpha)`$, clipped to $`[0,1]`$.

The circuit uses at most $`\lfloor(n-k)/2\rfloor`$ CNOTs in one layer given direct connectivity for the prescribed disjoint pairs. The conditional change of basis runs independently within each pair. No extra quantum systems are needed. The orientation and pair readouts together use $`O(n)`$ local readouts and classical operations.

### Bias and variance

Write $`x\in\{-1,+1\}^n`$ for a product $`C`$-basis string. The average of $`\prod_{i\in S}x_i`$ over even subsets of $`B`$ is one when all signs on $`B`$ agree and zero otherwise. If both signs occur on $`B`$, toggling a fixed opposite-sign pair is a bijection of the even subsets and reverses the sign of the product. For fixed $`x,A`$, the average of $`W`$ is therefore $`\Pr(G=1\mid x,A)`$ times the indicator that $`x_B`$ is constant.

The two constant strings on the whole batch contribute $`1-\alpha`$ and $`\alpha`$, respectively. For a mixed string, all signs of one type must lie in $`A`$ in order for $`x_B`$ to be constant. Pick one fixed site of each type. The probability that $`A`$ contains at least one of those two sites is at most $`2k/n`$, which bounds the probability that $`x_B`$ is constant. Both the orientation and pair sign effects are diagonal in the product $`C`$ basis, so this analysis applies to an arbitrary $`\rho`$ by averaging over its diagonal. If $`F=1-e`$, it gives

```math
\mathbb E W=(1-\alpha)F+\nu,\qquad
0\leq\nu\leq(\alpha+2k/n)e.
```

The orientation signs for the all-positive string have mean $`1/\sqrt{2}`$. Hoeffding's inequality gives $`\alpha\leq\exp(-k/4)`$. Choose $`k`$ so that $`\alpha\leq\min(e_0,r/8)`$ and take $`n\geq16k/r`$. These choices make the estimator's bias at most $`r e/2`$. Since $`W\in\{-1,0,+1\}`$, the pointwise inequality $`(1-W)^2\leq2(1-W)`$ gives

```math
\operatorname{Var}(W)\leq 2\bigl(1-\mathbb E W\bigr)\leq2(e+\alpha).
```

Bernstein's inequality bounds the statistical error of the rescaled mean by $`r e/2`$ with probability at least $`1-\delta`$ once the shot count reaches $`O(r^{-2}e_0^{-1}\log(1/\delta))`$. The two terms in the error bound sum to at most $`re`$. Clipping to $`[0,1]`$ can only decrease the absolute error.

### A version with fixed readout bases within each shot

The relative guarantee can also be obtained without a basis change conditioned on a midcircuit result. Take $`k`$ with the same parity as $`n`$, break a majority tie with a fair coin, and keep the orientation readout on $`A`$. Draw a uniform perfect matching of the remaining even number $`L=n-k`$ of sites. On each pair, apply the same CNOT, read $`Z_j`$, and choose the $`X_i`$ or $`Y_i`$ basis by a fair coin before measuring. Keep the final sign when the chosen basis matches the branch. In the other cases, discard that sign. Record $`-1`$ only on a kept negative sign and $`+1`$ on all other outcomes.

The negative-score effect for this modified readout is $`(I-C_iC_j)/4`$. Its signed observable is therefore $`(I+C_iC_j)/2`$. After multiplying the scores over the matching, the mean on a $`C`$-basis string is one if the signs match on every pair and zero if any pair crosses between opposite signs. For a mixed string on $`B`$ with $`m`$ negative signs, a matching with no crossing is impossible for odd $`m`$. For even $`m`$ it occurs with probability

```math
\frac{(m-1)!!(L-m-1)!!}{(L-1)!!},\qquad 2\leq m\leq L-2.
```

This probability is at most $`1/(L-1)`$, attained for $`m=2`$ or $`m=L-2`$. In fact the ratio of consecutive probabilities at $`m`$ and $`m+2`$ is $`(m+1)/(L-m-1)`$, so the maximum is at an endpoint. The mean of $`W`$ has the same form, with $`0\leq\nu\leq(\alpha+2k/n+1/(L-1))e`$. A sufficiently large constant in the condition on $`n`$ absorbs the additional term. The variance calculation stays the same. This variant uses $`L/2`$ CNOTs per shot and approximates the all-equal projector after averaging over the matching. The exact even-subset estimator measures a chosen parity instead.

## A lower bound for one batch at a time

Consider the two product states $`\lvert T_+\rangle^{\otimes n}`$ and $`\lvert T_-\rangle^{\otimes n}`$. For a rank-one stabilizer projector, let $`p_+`$ and $`p_-`$ be its probabilities on the two states. Expand that projector as $`2^{-n}`$ times the sum of its signed Pauli stabilizers. A term containing $`Z`$ has zero expectation. An $`I,X,Y`$ term of weight $`w`$ has expectation $`(\pm 1/\sqrt{2})^w`$ up to its stabilizer sign. Thus there are integers $`u,v`$ such that

```math
p_+=\frac{u+v\sqrt{2}}{D},\qquad
p_-=\frac{u-v\sqrt{2}}{D},\qquad
D=2^{n+\lceil n/2\rceil}.
```

The two probabilities are conjugate in $`\mathbb Q(\sqrt{2})`$. They vanish together. If both are positive, their product is a positive integer divided by $`D^2`$, so $`p_-/p_+\leq D^2`$ because $`p_-\leq1`$.

The same likelihood ratio bound holds for stabilizer circuits with arbitrary adaptive Pauli measurements, stabilizer ancillas, and classical randomness. To see this, first fix the classical coins. Refine an outcome by retaining every measurement result and measuring any output wires in the computational basis. On the fixed measurement branch the operations are Clifford gates and Pauli projections. Apply that branch to one half of $`n`$ stabilizer Bell pairs and measure the remaining output wires. The resulting reference state is a subnormalized pure stabilizer state or zero. It is proportional to the transpose of the refined measurement effect, so the effect on the input is a nonnegative scalar times a rank-one stabilizer projector. The scalar cancels in the likelihood ratio. Discarded wires can be measured just before discard and their extra outcomes ignored. Coarse-graining the resulting classical records preserves the likelihood ratio bound.

Form the commuting family $`\rho_e=(1-e)\lvert T_+\rangle\!\langle T_+\rvert^{\otimes n}+e\lvert T_-\rangle\!\langle T_-\rvert^{\otimes n}`$. For probabilities $`Q_e=(1-e)p_++e p_-`$ of any adaptive one-batch experiment, compare $`e=e_0`$ and $`e'=e_0(1+4r)`$ when $`0\lt r\leq1/4`$. The two relative-error intervals are disjoint and both inputs are in the promised range. With the sum over outcomes of the chosen experiment,

```math
D_{\mathrm{KL}}(Q_{e'}\Vert Q_e)
\leq\chi^2(Q_{e'}\Vert Q_e)
\leq\frac{(e'-e)^2}{1-e}\sum_{p_+\gt 0}\frac{(p_--p_+)^2}{p_+}
\leq\frac{(e'-e)^2}{1-e}(D^2-1).
```

The chain rule sums this bound over shots even when their circuits depend on earlier outcomes. A successful relative estimator distinguishes the two parameters with both error probabilities at most $`\delta`$. For $`\delta\leq1/4`$, data processing to that binary decision requires transcript relative entropy of order $`\log(1/\delta)`$. This proves a shot lower bound of $`\Omega(D^{-2}r^{-2}e_0^{-2}\log(1/\delta))`$. For $`1/4\lt r\lt 1/3`$, comparing $`e_0`$ to $`2e_0`$ gives the same statement up to constants.

Even unrestricted measurements of $`\rho_e^{\otimes N}`$ can be simulated from $`N`$ noiseless Bernoulli draws from parameter $`e`$, followed by state preparation and measurement. The same two-point argument on those draws gives $`\Omega(r^{-2}e_0^{-1}\log(1/\delta))`$. Combining the lower bounds yields

```math
N=\Omega\!\left(\frac{\log(1/\delta)}{r^2}\max\left\{e_0^{-1},\;2^{-3n}e_0^{-2}\right\}\right),\qquad 0\lt r\lt 1/3.
```

For fixed $`n`$, additive estimation at precision $`r e_0`$ supplies a matching upper bound in its dependence on $`e_0`$. For fixed $`r`$, taking $`n\leq c\log_2(1/e_0)`$ with any fixed $`c\lt 1/3`$ rules out the inverse-infidelity rate as $`e_0`$ tends to zero. Batches exceeding a sufficiently large multiple of $`\log(1/e_0)`$ achieve that rate. The constants in the width bounds differ.

## Relation to earlier benchmarks

Lee et al. obtain inverse-infidelity scaling for suitable fixed-size multiqubit targets through stabilizer outcomes that are orthogonal to specified target-preserving symmetry sectors. Their Theorem 3 applies to CZ and CCZ resource states. For tensor powers of the equatorial T state, the shared zero outcomes above leave the all-negative component invisible to dark-outcome tests at fixed width. Takahashi and Fujii benchmark arbitrary pure targets using a two-copy Bell part and a coherence correction. Their Bell part consumes two independent copies of the entire target register. Here the paired qubits are sites of the same batch and may be correlated. [Lee et al., PRL 136, 050602 (2026), Theorems 1–3](https://doi.org/10.1103/fwjt-mw2c) · [Takahashi and Fujii, arXiv:2610.05222, Section II and Appendix B](https://arxiv.org/abs/2610.05222)
