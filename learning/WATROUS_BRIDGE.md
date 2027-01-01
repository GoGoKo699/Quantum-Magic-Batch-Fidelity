# From Watrous to magic-batch fidelity

A source delivers an $`n`$-qubit register in some state $`\rho`$. The reference is the batch of $`n`$ ideal resource states used to inject the $`T`$ gate. The benchmark is the overlap with that entire target. The central question is what the verifier can learn from single-qubit Pauli measurements and what changes when the verifier can couple disjoint pairs of qubits.

The educational anchor is **John Watrous, *The Theory of Quantum Information***, Cambridge University Press, 2018. The sections below use the **standard-layout January 2018 prepublication manuscript** linked on [the author's books and courses page](https://jhwatrous.github.io/books-and-courses.html). Use the [30-milestone map](MILESTONES.md) for the learning order and the [science model](../science/model.md) for the theorem assumptions.

## Targeted readings

| Topic | Sections from the anchor | How the project uses them |
|---|---|---|
| Operators, tensor products and spectra | [Sections 1.1.2–1.1.3](https://jhwatrous.github.io/TQI.1.pdf) | Build the target projector and calculate the eigenvalues of the effective observables. |
| Distributions, expectations and variance | [Section 1.2.2](https://jhwatrous.github.io/TQI.1.pdf) | Average a random subset score and distinguish its expectation from the accuracy of a sample mean. |
| Registers, density operators and reductions | [Sections 2.1.1–2.1.3](https://jhwatrous.github.io/TQI.2.pdf) | Separate correlations within one batch from independent preparations of the whole register. |
| Channels and measurements | [Sections 2.2.1–2.2.2 and 2.3.1–2.3.2](https://jhwatrous.github.io/TQI.2.pdf) | Pull measurements back through gates and combine settings and outcomes into the measurement effects of one score. |
| Distinguishability and pure-state fidelity | [Sections 3.1.1 and 3.2.1](https://jhwatrous.github.io/TQI.3.pdf) | Interpret fidelity as a pure-target overlap and connect an estimator to a two-hypothesis decision. |
| Relative entropy and classical data processing | [Sections 5.1.1–5.1.2](https://jhwatrous.github.io/TQI.5.pdf) | Track the information in classical records after randomization or coarse-graining. |
| Bell measurements and classical outcomes | [Section 6.3.1, especially Example 6.50](https://jhwatrous.github.io/TQI.6.pdf) | Identify the two Bell-basis signs at a skipped site and follow how they enter the decoded terminal measurement. |

## Notation and conventions

| Watrous convention | Project convention | Meaning |
|---|---|---|
| $`u, u^*, uu^*`$ | $`\lvert\psi\rangle,\langle\psi\rvert,\lvert\psi\rangle\langle\psi\rvert`$ | A vector, its adjoint, and its pure-state projector. |
| $`\mu(a)`$ | $`E_a`$ | The effect of outcome $`a`$. Its probability is $`\mathrm{Tr}(E_a\rho)`$. |
| $`\mathrm F(\rho,\sigma)`$ | $`F=\mathrm F(\rho,P^{\otimes n})^2`$ | The benchmark uses squared fidelity with a pure target, hence $`F=\mathrm{Tr}(\rho P^{\otimes n})`$. |
| $`\mathrm D(p\Vert q)`$ | $`D_{\mathrm{KL}}(p\Vert q)`$ with natural logarithms | Relative entropy of classical records. Multiply the base-two convention by $`\ln 2`$. |

Write $`C=(X+Y)/\sqrt 2`$, $`P=(I+C)/2`$, and $`\lvert T_+\rangle=(\lvert0\rangle+e^{i\pi/4}\lvert1\rangle)/\sqrt2`$. The vector $`\lvert T_+\rangle`$ is the $`+1`$ eigenvector of $`C`$, and $`P`$ projects onto that vector. For an i.i.d. sequence of $`N`$ batches, the state is $`\rho^{\otimes N}`$. The single batch $`\rho`$ can have correlations across its $`n`$ physical sites.

## From a measurement effect to the fidelity score

Watrous's measurement framework gives the probability of each elementary record. If the experiment produces score $`s_a`$ on record $`a`$, its mean is $`\mathrm{Tr}(\rho\sum_a s_aE_a)`$. Choosing the scores therefore chooses the effective observable. For one qubit, choose $`X`$ or $`Y`$ with equal probability and record its eigenvalue multiplied by $`\sqrt 2`$. The effective observable is $`C`$. Keeping only the unscaled sign instead produces the two effects $`(I\pm C/\sqrt2)/2`$.

The target projector expands into an average of $`2^n`$ subset observables. A fair independent choice at each site samples that average directly:

```math
P^{\otimes n}=2^{-n}\sum_{S\subseteq[n]} C_S,
\qquad C_S=\bigotimes_{i=1}^n
\begin{cases}C,&i\in S,\\I,&i\notin S.\end{cases}
```

Implementing every selected site by the one-site score could multiply the score bound by $`\sqrt 2`$ at each site. The [two-site circuit](../science/circuit.md) groups those sites into pairs. A CNOT followed by a computational-basis measurement of its target selects between a control $`Y`$ measurement and a control $`X`$ measurement. Pulling the joint score back through the CNOT gives the observable $`C\otimes C`$ with score in $`\{+1,-1\}`$. The one-site scaling then appears at most once. The trace formula remains valid on an entangled batch because the effects for disjoint pairs form a tensor-product measurement on that batch.

For a two-qubit example with $`S=\{1,2\}`$, suppose the target reports $`+1`$ in its $`Z`$ measurement. Measure $`Y`$ on the control and retain its sign. A target $`-1`$ report calls for $`X`$. Both branches contribute to the same pair mean. On $`\lvert T_+\rangle\otimes\lvert T_-\rangle`$, the ideal pair score is always $`-1`$. The global fidelity estimate also samples the two singleton subsets and the empty subset. Together these four settings have mean zero on this example.

## From Bell measurements to a terminal line circuit

Example 6.50 lists the two-qubit Bell basis. Its states are simultaneous eigenvectors of $`ZZ`$ and $`XX`$, so the outcome of a local Bell measurement records both signs. In [terminal line readout](../science/terminal-line-fidelity.md), a skipped site produces those two signs from its adjacent ports. Multiplying $`ZZ`$ signs along a segment with its endpoint reports gives the relative $`Z`$ sign of the two selected data sites. Multiplying all $`XX`$ signs with the selected data reports gives the global equatorial sign.

Use Sections 2.3.1 and 2.3.2 to check the joint measurement. For instance, on selected sites $`1,3,5`$, the first decoded relative sign measures $`Z_1Z_3`$. It commutes with the decoded global $`X_1X_3X_5`$ because their supports overlap in two places. The product of the two report signs has the effect of measuring the product of those operators. The proof checks every such product to identify the joint outcome law. The same measurement-effect framework supports the sister project's [readout of products of Majorana bilinears](https://github.com/GoGoKo699/Fermionic-Correlation-Readout/blob/main/science/dimer-fidelity.md).

## From discrimination to the detector budget

Use Sections 2.1.3 and 3.1.1 to compare a perfect batch with one that has a uniformly placed $`T_-`$ in an otherwise perfect register. Global fidelities are one and zero. Outside the future neighborhood of a fixed defect the entire ideal record has the same law in the two experiments. The [report-count proof](../science/report-depth.md) couples these outside outcomes, then supplies a tester with the common table of ideal possibilities. Dropping the table recovers the actual experiment, so a limit on this tester also limits the verifier.

For a four-site classical example, let the defect flip one distinct detector bit at each possible site. Suppose every detector independently flips its answer with probability $`1/10`$. For just one known changed bit the likelihood ratio has variance $`64/9`$ under the perfect source. With the position hidden, average the four ratios. Their independence in this example reduces the variance to $`16/9`$. If all four defects changed the **same** bit, the variance would stay at $`64/9`$. The quantum proof counts how many changes can overlap at depth $`D`$. The [finite check](../verification/check_report_depth.py) enumerates the two classical experiments. These classical examples illustrate the reduction and assume no physical measurement in the magic basis.

Why does a block code help? Section 2.3.1 lets you view a reversible map on computational labels followed by measurement as a relabeling of effects. The code maps different labels to different strings, so the noiseless law is unchanged after decoding. Nearby sites share redundancy by transporting their labels before detection. Use [M22 and M23](MILESTONES.md#m22-routing-paired-measurements-on-a-line) to compare this cost to the paired readout.

## From local effects to noisy population recovery

The product $`C`$ eigenbasis defines a probability distribution $`p(x)`$ for the batch. The all-positive string has probability $`F`$. The unscaled two-outcome measurement above is diagonal in that basis. Given the label at a site, it flips the sign with probability $`(1-1/\sqrt2)/2`$. The whole vector is therefore a sample from $`p`$ passed through independent binary symmetric channels. This distribution identity holds when $`\rho`$ has coherences because diagonal effects only sample its diagonal entries in that basis.

For the reverse direction, choose states that are already diagonal in the product $`C`$ basis. For those states, an adaptive single-qubit Pauli protocol can be simulated from one noisy vector and local randomness. The first $`X`$ or $`Y`$ read on an untouched site can use that site's noisy sign. A first $`Z`$ read has an input-independent fair sign. Once a site has been measured, its conditional single-site state is known and later reads use that state. The [complete reduction](../science/local-pauli.md) gives the simulation for the whole adaptive transcript and imports the sharp classical single-coordinate rate. The [related work](../references/RELATED_WORK.md) identifies the classical theorem and the distinct phase-state protocol with shared-control fan-out.

## From noisy parity reports to the additive frontier

The [noisy pair proof](../science/noisy-pair-frontier.md) combines two uses of classical processing. Randomly matching the sites converts the fidelity question to the nearly equivalent mass at zero parity, weighted by one orientation read. A linear program chooses a bounded score of the reported parity weight. In the other direction, a stochastic map reproduces both reports of any allowed Clifford pair using two noisy site bits. This is a data-processing comparison in the sense of the anchor's Section 5.1, with the noisy-input exponent and the specific channel simulation supplied by the project proof.

## Near-unit fidelity and physical measurement costs

An additive fidelity guarantee treats all points of the interval $`[0,1]`$ alike. An estimate of small infidelity $`e=1-F`$ at relative error $`r`$ needs an additive error at most $`re`$. The project adapts the subset score to that scale by averaging over even subsets in one part of a batch and using the other part to read the overall sign. The even-subset mean singles out the two constant sign patterns, and the majority measurement distinguishes their signs with a calibrated error. The [high-fidelity analysis](../science/high-fidelity.md) bounds both the bias and variance and gives a lower bound under general one-batch stabilizer access. The field-conjugation and noisy-population results are supplied by the project proofs and research literature.

The [connectivity analysis](../science/connectivity.md) prices the swaps needed when the pair endpoints lack direct edges. The [terminal line construction](../science/terminal-line-fidelity.md) gives an ideal additive circuit using auxiliary ports. The [readout-noise analysis](../science/readout-noise.md) identifies what calibration or added sampling buys under the paired receiver's report model.

<a name="deep-readout"></a>

## How many reports are needed at large depth?

At depth equal to the line length, can one protect a global decision with a constant number of noisy detector reports? Why would simply encoding every ideal terminal bit miss this possibility?

**Solution.** Gather the qubits into a constant number of blocks. Test each entire block coherently against its target and repeat the resulting one-bit decision before noisy readout. Keeping a copy of every original terminal label would cost order n reports. The block test needs a broader gate set than Clifford processing.

[Full argument](../science/deep-readout.md) · [Check the calculation](../verification/check_deep_readout.py)
