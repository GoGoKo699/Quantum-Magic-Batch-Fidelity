# The number of noisy reports on a line

A single flipped report can change the parity of a long measurement record. Encoding each intended bit by repetition before measurement protects the record at a logarithmic cost per site. Can a verifier save reports by protecting several sites together, or by extracting only the final score?

For the [product target](model.md), the answer depends on how far a local error can travel before detection. At fixed positive report noise and a bounded number of batches, one layer across neighboring sites costs order $`n\log n`$ reports. With logarithmic cross-site depth, order $`n`$ reports suffice. The lower bound applies even to a device designed to output just one decision about the fidelity.

## Task and theorem

There are $`n`$ sites on a line. Each shot supplies a fresh copy of an arbitrary joint state $`\rho`$, one qubit per site. Estimate $`F=\mathrm{Tr}(\rho P_+^{\otimes n})`$ where $`P_+=(I+(X+Y)/\sqrt 2)/2`$. Fix additive tolerance $`0\lt a\lt 1/2`$ and failure probability $`0\lt b\lt 1/2`$.

* Start each shot with clean local auxiliaries. Use ideal Clifford gates with arbitrary on-site connectivity. A cross-site layer consists of gates on disjoint qubit pairs across neighboring sites. The budget is $`D`$ such layers per shot. Local work is accounted for separately.
* In a single terminal round, measure individual qubits in predetermined Pauli bases. Each recorded bit flips independently with fixed probability $`0\lt q\lt 1/2`$, independent of the ideal record. All reports count, including discarded and redundant bits. An unmeasured wire gives no classical information.
* A verifier can choose the circuit, report locations and number of reads from earlier shots and private randomness. It carries only a classical record across shots. There is no intermediate measurement, conditioning on success or free noiseless readout.

**Theorem.** Uniformly for integers $`1\le D\le \log_2 n`$, the optimal total number of detector reports at bounded batch count has order

```math
\Theta\!\left(\frac{n\log n}{D}\right).
```

A Clifford verifier attains this order with a deterministic report cap and $`O(a^{-2}\log(2/b))`$ batches. For every fixed cap $`B`$ on batches, the lower bound holds even for the **expected** number of reports on the perfect target, with constants depending on $`B,b,q`$. It allows arbitrary ideal unitary gates with the same geometry. No uniformity as $`q`$ approaches zero or one half is asserted.

## One random defect per batch

Consider the two possible factory states

```math
\rho_0=P_+^{\otimes n},\qquad
\rho_1=\frac1n\sum_{i=1}^n Z_i\rho_0 Z_i .
```

Their fidelities are one and zero. Since $`Z\lvert T_+\rangle=\lvert T_-\rangle`$, even a single defect makes the entire register orthogonal. Under the second hypothesis the site is drawn afresh on each shot. The verifier cannot locate one faulty site on an early batch and concentrate its later resources there.

Fix one shot, its history and its random settings. Suppose it uses $`m`$ reports. Write $`C_i`$ for all report positions on sites within distance $`D`$ of $`i`$, keeping every bit at those sites separately. Two facts will be useful.

1. The ideal joint marginal outside $`C_i`$ is identical on the perfect state and on defect $`i`$. Pull any joint effect on those outside outputs back through the circuit. Its support misses the input at site $`i`$, so it commutes with $`Z_i`$. Individual marginal equality alone would be insufficient.
2. Each report belongs to at most $`2D+1`$ sets, so $`\sum_i |C_i|\le(2D+1)m`$. A set can meet only sets centered within distance $`2D`$. Both counts hold for any local auxiliary width.

### A common table of ideal outcomes

Sample an ideal perfect-state record $`X`$. For every $`i`$, copy its entries outside $`C_i`$ to $`X_i`$. Fill in the remaining entries using the ideal defect law conditioned on that outside record. This is possible by the joint marginal equality. Make the draws conditionally independent given $`X`$. This table is a mathematical coupling of classical laws. It requires no joint quantum measurement.

Use the same table distribution under both hypotheses, independently of the random defect index. Giving the table to a hypothetical tester can only improve discrimination. On subtracting $`X`$ by bitwise XOR, the noisy record is now independent Bernoulli flips $`Z`$ under the perfect state, and $`Z\oplus u_i`$ for uniform $`i`$ under the other state, where $`u_i=X_i\oplus X`$ vanishes off $`C_i`$. This step retains all possible correlations in the ideal record.

### A finite bound for uneven report counts

Let $`K\ge 0`$ be an integer. Replace each mask for which $`|C_i|\gt K`$ by the zero mask. The probability that this changes the coupled sample is at most $`(2D+1)m/[n(K+1)]`$. For each remaining or replaced mask let $`S_i`$ be its support and $`L_i`$ the likelihood ratio of the shifted noise law to the original one. For one flipped coordinate the ratio is $`q/(1-q)`$ on zero and its reciprocal on one. Its first moment is one and its second moment is

```math
A=1+\frac{(1-2q)^2}{q(1-q)}.
```

Independence of the detector flips gives $`\mathbb E[L_i L_j]=A^{|S_i\cap S_j|}`$. For a fixed table, the chi-squared divergence of the modified mixture from the unshifted noise is

```math
\mathbb E\!\left[\left(\frac1n\sum_i L_i-1\right)^2\right]
=\frac{1}{n^2}\sum_{i,j}\left(A^{|S_i\cap S_j|}-1\right)
\le \frac{4D+1}{n}(A^K-1).
```

Disjoint supports contribute zero. Cauchy–Schwarz bounds total variation by half the square root of this divergence. Averaging over the common table and restoring the omitted masks gives the single-shot bound

```math
\mathrm{TV}\le \frac{(2D+1)m}{n(K+1)}
+\frac12\sqrt{\frac{(4D+1)(A^K-1)}{n}} .
```

The truncation matters. A large register at one site could otherwise dominate the second moment while touching very few defect locations.

### Adaptive shots

Pad a stopped protocol with empty shots up to $`B`$. Compare consecutive experiments using the perfect source on the first $`t`$ shots and the mixed source on the rest, increasing $`t`$ from zero to $`B`$. Each comparison has the same perfect-source prefix under both laws. After the differing shot the same stochastic continuation acts on the record. Therefore the total variation of the transcripts is at most the sum of the single-shot bounds averaged over perfect-source histories and settings.

Threshold the fidelity estimate at one half. The probability of deciding for the perfect state differs by at least $`1-2b`$ between hypotheses. For total report count $`M`$, this proves

```math
1-2b\le\frac{(2D+1)\mathbb E_0 M}{n(K+1)}
+\frac B2\sqrt{\frac{(4D+1)(A^K-1)}{n}} .
```

For example, $`n=65{,}536`$, $`D=1`$, $`q=b=0.1`$, $`B=4`$ and $`K=2`$ force more than 43,213 expected reports on the perfect source. This is a necessary condition only. For the asymptotic bound choose $`K=\lfloor\ln n/(2\ln A)\rfloor`$. The square-root term tends to zero uniformly over the stated depths. Rearranging gives the lower bound.

## Protect several sites together

Start with the [terminal Bell-link circuit](terminal-line-fidelity.md). Its ideal score lies in $`[-2,2]`$, has mean $`F`$, and uses one cross-site CNOT layer. Each site has at most three bits to read, two ports and one data qubit. Rotate each intended measurement into the computational basis and defer all detection.

**Gather.** Partition the line into contiguous blocks of at most $`L=1+\lfloor(D-1)/9\rfloor`$ sites, using $`J=\lceil n/L\rceil`$ blocks. In each block, move all three-bit packets toward the left endpoint. Pad shorter packets with zeros. At each step every nonendpoint site sends its current packet one edge left by SWAP into an empty receiving buffer. Receiving and sending wires are distinct. The vacated wires become the next receiving buffer. The endpoint stores each arrival separately. Three serial lanes of three CNOTs per SWAP use at most nine cross-site layers per step. After at most $`L-1`$ steps the packets are in order at the endpoint and the total depth is at most $`D`$.

**Encode.** Pad each block to $`k=3L`$ input bits. Choose a binary linear code of length $`s`$ and dimension $`k`$ with minimum Hamming distance at least $`s/4`$. A random binary generator with independent fair entries maps each fixed nonzero message to independent fair bits. Hoeffding's inequality and a union bound imply that a generator fails the distance test with probability at most $`2^k e^{-s/8}`$. Take $`s`$ large enough that

```math
2^k e^{-s/8}\le 1/2,\qquad
2^k e^{-s(1-2q)^2/8}\le \frac{a}{8J}.
```

The same verified generator works for all blocks. Order the columns so that the first $`k`$ are independent. Implement their invertible linear map by local CNOTs and swaps, then compute each remaining column as a parity of those first outputs into a clean bit. The resulting reversible circuit maps each message and zeros to its codeword. This is coherent processing of computational labels. Because different labels give distinct codewords, terminal measurement samples exactly the encoded ideal joint distribution even on entangled inputs.

**Decode and score.** Measure every code bit. Decode each block to a nearest codeword with deterministic tie breaking. A competitor at distance $`d`$ can win or tie only if at least half of the differing positions flip. This has probability at most $`e^{-d(1-2q)^2/2}`$ by Hoeffding's inequality. Summing over competitors and blocks bounds the probability of any wrong packet by $`a/8`$, conditional on every ideal label string. Return the original score on the decoded bits, ignoring padding. The score changes by at most four, so its bias is at most $`a/2`$. Averaging at least $`32a^{-2}\ln(2/b)`$ independent scores completes the guarantee. Every trial contributes, including empty sampled subsets.

### Resources and limits

One can take $`s=O_q(k+\log(J/a))`$. Each shot uses $`Js`$ noisy reports and $`O(n+Js)`$ wires including initialized auxiliaries. Reinitialize auxiliary wires between shots. Gathering uses $`O(nL)`$ cross-site CNOTs. The encoders need $`O(Jks)`$ on-site gates by binary elimination and parity computation. At fixed tolerance the report count is $`O_q(n\log(n)/D)`$ and total gate count is $`O_q(n\log n)`$. These are distinct costs. The block endpoints may need logarithmically many qubits at one site.

Before the experiment one can test all nonzero messages for each random generator, using at most two trials in expectation. A simple exhaustive decoder and generator check cost $`O(2^k ks)`$ bit operations per block and per candidate, respectively. This is polynomial for the stated depths. Neither efficient hardware timing nor optimal decoding work follows. The argument does not extend unchanged to errors before encoding, correlated detector flips, within-shot feedforward or coherent memory across batches.

See [comparisons and attribution](../references/RELATED_WORK.md#protecting-terminal-reports) and [finite checks](../verification/README.md#report-count-and-cross-site-depth).

## Can unlimited batches save detector reports?

Even with no cap on the number of fresh batches, a terminal verifier on a line still needs order n log n / D expected reports on the perfect source for depths up to log₂ n. See the [derivation and assumptions](unlimited-batches.md).
