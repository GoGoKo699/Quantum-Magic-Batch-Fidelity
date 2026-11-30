# Optimal additive fidelity with noisy pair readout

Let $`F`$ be the overlap with the all-positive product magic state, as in the [model](model.md). A block may apply a two-qubit Clifford to a disjoint pair of data qubits, then destructively read one Pauli on each output. The first and second results undergo independent flips with known probabilities $`p,q\in[0,1/2)`$. Blocks use the same rates, and every site belongs to at most one block. The batch budget bounds the number of fresh preparations on every branch. The protocol may choose its disjoint pairs, Clifford gates, readout order and Pauli bases by classical adaptation. It may keep both reported bits. A site outside the pairs can instead receive a single Pauli read with known, independently applied report noise and contrast bounded below by a positive constant. An experiment uses independent preparations of the same batch. The receiver has direct couplings for every selected pair, and the physical gates and measurement projections are ideal.

**Result.** For fixed sufficiently small additive tolerance $`a\gt0`$ and fixed failure probability $`0\lt b\lt1/2`$, the minimax batch budget $`N_*`$ satisfies

```math
\log(2+N_*)=\Theta\!\left(1+[n(p+q)]^{1/3}\right).
```

The constants are uniform in batch size and in both report rates. Thus a bounded cumulative rate $`n(p+q)`$ is necessary and sufficient for bounded batch cost, and a fixed positive rate gives the stretched-exponential scale in $`n`$. The proof addresses additive fidelity even when the true state is coherent in the product magic basis. Relative precision near unit fidelity has a separate [analysis](readout-noise.md#relative-infidelity).

## Random matching and one orientation read

Write the latent word $`x\in\{0,1\}^n`$ for the product magic-basis labels, with $`x_i=0`$ at a positive site. At each site independently apply the identity or $`C=(X+Y)/\sqrt{2}`$ with equal probability and average over those choices. The latter is a one-qubit Clifford, implemented by $`SX`$ up to phase. This local dephasing keeps $`F`$ unchanged and replaces the arbitrary input by a classical mixture of product magic-basis states. The diagonal distribution can be arbitrarily correlated.

Draw a fresh uniform permutation of the $`n`$ sites. Read the first site by choosing $`X`$ or $`Y`$ uniformly. When $`n`$ is even, leave the second site unread. Pair the remaining sites consecutively in the permutation. This gives $`m=\lfloor(n-1)/2\rfloor`$ pairs. If the reported singleton sign is $`\sigma\in\{+1,-1\}`$ and the known singleton contrast is $`c_s\gt0`$, use the orientation score

```math
H=\frac{1+\sqrt{2}\,\sigma/c_s}{2},\qquad
\mathbb E[H\mid x,\text{permutation}]=\mathbf{1}_{x_{\rm first}=0}.
```

On every pair, apply the [CNOT receiver](circuit.md#read-one-equatorial-pair) and select the second basis from the reported first outcome. Use the second sign as the parity report. Conditional on the two latent signs, the correct basis returns their product with certainty and the wrong basis returns a fair sign. To see this, for $`s_i=(-1)^{x_i}`$ and $`s_j=(-1)^{x_j}`$, the two true target sectors have equal probability. The post-CNOT control states are proportional to $`\lvert0\rangle+i s_i s_j\lvert1\rangle`$ and $`\lvert0\rangle+s_i s_j\lvert1\rangle`$, respectively, up to global phase. Their Pauli axes are $`Y`$ and $`X`$.

The parity report consequently has contrast $`(1-p)(1-2q)`$. With encoded parity vector $`z`$ and reported vector $`Y`$, this means that each $`z_i`$ is observed through an independent binary symmetric channel of rate

```math
\beta=\frac{1-(1-p)(1-2q)}2=\frac{p}{2}+q-pq.
```

In the parameter range $`p+q\le1/4`$, the rate $`\beta`$ is of order $`p+q`$ and stays away from $`1/2`$. Conditional on the word and permutation, the singleton and pair readouts are independent.

### Matching bias

Under the uniform permutation, a word of weight $`k`$ puts its minus signs in a uniformly random $`k`$-subset of positions. To contribute to $`\mathbf{1}_{x_{\rm first}=0}\mathbf{1}_{z=0^m}`$, the first position must be plus and each pair must be monochromatic. If $`n=2m+1`$, a mixed word contributes with probability zero for odd $`k`$. For $`k=2j`$ with $`1\le j\le m`$, the probability is $`\binom{m}{j}/\binom{2m+1}{2j}`$. The ratio of successive terms is $`(2j+1)/(2m+1-2j)`$, which increases with $`j`$. The endpoints both give $`1/n`$, bounding every term.

If $`n=2m+2`$, the second position must be plus for even $`k=2j`$ and minus for odd $`k=2j+1`$. In each case the numerator is $`\binom{m}{j}`$, and the denominator is $`\binom{2m+2}{k}`$. For even $`k`$, the previous odd-width bound applies after multiplying by $`(2m+2-2j)/(2m+2)`$. For odd $`k`$, the consecutive ratio is $`(2j+3)/(2m+1-2j)`$, again increasing, and the two endpoints give $`1/n`$. The all-positive word always contributes and the all-negative word never does. Averaged over the batch mixture, the resulting acceptance probability lies in $`[F,F+1/n]`$.

### Score and copy cost

Let $`\Phi_{wj}`$ be the probability that $`m`$ latent parity bits of weight $`j`$ have reported weight $`w`$. It is the convolution of $`\mathrm{Bin}(j,1-\beta)`$ and $`\mathrm{Bin}(m-j,\beta)`$. Once for the chosen width and rates, solve

```math
\text{minimize }\lVert g\rVert_\infty
\quad\text{subject to}\quad
\lVert\Phi^{\mathsf T}g-e_0\rVert_\infty\le a/4,
```

where $`e_0`$ denotes the coordinate vector of weight zero. The [bounded-score estimate below](#uniform-classical-bounds) gives $`\lVert g\rVert_\infty\le\exp(O_a(1+[m\beta]^{1/3}))`$. Return the clipped mean of $`H g(|Y|)`$ across independent batches. The mean differs from $`F`$ by at most $`1/n+a/4`$. Conditioned on the word and permutation, the expected score is the singleton indicator times a number within $`a/4`$ of the all-even indicator. When $`n\ge4/a`$, Hoeffding's inequality makes the remaining error at most $`a/2`$ with $`O_{a,b,c_s}(\lVert g\rVert_\infty^2)`$ batches. This gives the claimed upper bound for $`p+q\le1/4`$.

For $`n\lt 4/a`$, a bounded number of singleton-only batches suffices at fixed $`a,b,c_s`$. For $`p+q\gt1/4`$, singleton-only readout also suffices for the stated asymptotic bound. Choosing $`X`$ or $`Y`$ at every site gives a noisy sign string with contrast $`c_s/\sqrt{2}`$. If contrasts differ but are all bounded below, additional independent flips reduce them to the common lower contrast. The same classical score bound then gives $`\exp(O_{a,b,c_s}(n^{1/3}))`$ batches.

| Resource | Random-matching receiver per batch |
|---|---|
| Quantum input and work space | One fresh $`n`$-qubit batch and no extra qubits |
| Gates | At most $`n`$ single-qubit twirl Cliffords and $`m`$ disjoint CNOTs in one entangling layer, plus local readout basis changes |
| Readout | $`2m+1`$ single-qubit Pauli measurements and one round of conditional basis selection |
| Classical work | A uniform permutation and parity weight tally using $`O(n)`$ word operations, then one table lookup and a running sum |
| Calibration and setup | Known independent report rates and one offline linear program with $`m+1`$ scores. Calibration runs and numerical score precision are separate resources |

Gate counts assume direct couplings for the randomly selected pairs. The [line-routing account](connectivity.md) treats the different matching schedule used by the ideal random-subset estimator.

## Converse with both pair reports

Consider the subfamily of states diagonal in the product magic basis. For a fixed block Clifford and first signed Pauli, pull both readouts through that Clifford to the input. For each possible first report, the corresponding two pulled-back Paulis commute, since the physical measurements are on separate outputs. Each is a signed nonidentity Pauli tensor. On a product magic-basis input the absolute mean of such a tensor is at most $`1/\sqrt{2}`$. Thus either sign has marginal probability at least $`\eta_0=(1-1/\sqrt{2})/2`$.

Let $`Q(r,s\mid x_i,x_j)`$ be the two-report channel, including the second basis choice as a function of the first report $`r`$. Fix a row $`(r,s)`$. With the second basis for $`r`$ fixed, expand over the joint outcomes of the two commuting input Paulis. The first reported sign has conditional probability at least $`p`$ given either true first sign. Ignoring its remaining dependence bounds the fine joint probability below by $`p`$ times the marginal probability of the corresponding noisy second sign, hence by $`p\eta_0`$. Likewise the second report has conditional probability at least $`q`$ given its true sign, and the first marginal gives the lower bound $`q\eta_0`$. Therefore every entry of $`Q`$ is at least $`\eta_0\max(p,q)`$.

Use one noisy bit per site with independent flip rate $`h=\eta_0\max(p,q)/16`$. Let $`B_h`$ be this two-by-two bit channel, with output indexing rows. For any pair, define the post-processing channel

```math
K=Q(B_h^{-1}\otimes B_h^{-1}).
```

Column sums of $`K`$ are one. For $`h\le1/8`$, each entry differs from the corresponding entry of $`Q`$ by at most the maximum column sum of absolute entries of $`B_h^{-1}\otimes B_h^{-1}-I`$. This equals $`(1-2h)^{-2}-1\le8h`$. The floor on $`Q`$ gives $`K\ge0`$, including when only one of the two reports is noisy. Hence the two noisy site bits followed by $`K`$ simulate the full pair record. A singleton is likewise simulated by an input-independent sign for $`Z`$ or by degrading the noisy site bit to the appropriate one-site contrast for $`X`$ or $`Y`$, accounting for any sign reversal.

The first-report marginal of $`Q`$, and therefore of $`K`$, is independent of the eventual second basis. The simulation can draw that report first and later use the appropriate conditional second-report law. This handles interleaving across pairs and adaptation to earlier outcomes. Conditional on the latent word the site noise bits are independent. Untouched sites can be used when the policy next selects them, and each pair only consumes its assigned two noise bits. The simulated record has the same joint law even if it includes choices, unused random coins, skipped measurements, and both reported results on completed pairs. Across batches the simulation uses fresh noisy words and keeps the policy's classical history.

A successful quantum estimator in the allowed model would therefore estimate the mass of the zero latent word from independent noisy words with bit-flip rate $`h`$. Since $`h=\Theta(p+q)`$, the lower bound below gives the claimed batch order. The simulation uses the measurement contract. Coupling extra data or ancillas, repeating a report on the same site or changing the measurement backaction would require a different comparison.

## Uniform classical bounds

The classical weight channel and score program come from [Polyanskiy, Suresh and Wu](https://proceedings.mlr.press/v65/polyanskiy17a/polyanskiy17a.pdf), particularly Equations (8), (13), and (65) and Section 4. Write $`d`$ for the number of bits and $`\nu\in[0,1/2)`$ for an independent bit-flip rate. Define $`\mu=\nu(1-\nu)/(1-2\nu)^2`$ and $`U=d\mu`$. The bounds here retain their constants as $`\nu`$ shrinks with $`d`$. In the converse it suffices to use $`\mu\le1/4`$.

For a coefficient vector $`\Delta`$, set $`f(z)=\sum_j\Delta_j z^j`$. The output weight coefficients $`\Phi\Delta`$ define the polynomial

```math
G(z)=(1-\nu+\nu z)^d
 f\!\left(\frac{(1-\nu)z+\nu}{1-\nu+\nu z}\right).
```

The change of variable maps the unit circle onto itself, and there $`\lVert G\rVert_\infty=\lVert f M\rVert_\infty`$, where $`M(w)=((1-2\nu)/(1-\nu-\nu w))^d`$. In particular,

```math
|M(e^{i\theta})|=(1+2\mu(1-\cos\theta))^{-d/2}.
```

**Upper bound on the score.** If $`\lVert\Delta\rVert_1\le1`$ and $`|\Delta_0|\ge\tau\gt0`$, Jensen's formula gives the angular average of $`\log|f|`$ at least $`\log\tau`$. Since $`|f|\le1`$, removing the complement of the arc $`|\theta|\le s`$ does not lower the integral. There is an angle in the arc with $`|f|\ge \tau^{\pi/s}`$. Also $`|M(e^{i\theta})|\ge\exp(-U\theta^2/2)`$. Taking $`s=\min(1,U^{-1/3})`$ (or $`1`$ at $`U=0`$) gives $`\lVert\Phi\Delta\rVert_1\ge\exp(-O_\tau(1+U^{1/3}))`$. Linear-program duality expresses the minimum score norm at bias $`\tau`$ as the supremum, over $`\Delta\ne0`$, of

```math
\frac{|\Delta_0|-\tau\lVert\Delta\rVert_1}{\lVert\Phi\Delta\rVert_1}.
```

The product binary symmetric channel is invertible and preserves the subspace of distributions uniform within each weight, so $`\Phi\Delta\ne0`$ when $`\Delta\ne0`$. Normalize $`\Delta`$ in the one-norm and restrict to a nonnegative numerator to use the arc bound. This gives a score of norm $`\exp(O_\tau(1+U^{1/3}))`$ as used above.

**Lower bound on the copy count.** Use the analytic function $`g_0(z)=(1-z)^2\exp(-(1+z)/(1-z))`$ from the hard-polynomial construction of Polyanskiy, Suresh and Wu. Its constant coefficient is $`e^{-1}`$ and the sum of absolute Taylor coefficients is at most $`e^{-1}+6\pi/\sqrt6\lt9`$. Indeed, the exponential has modulus at most one in the disk, differentiating $`g_0`$ gives derivative modulus at most six, and Parseval followed by Cauchy–Schwarz bounds the coefficient sum.

Take $`U\ge1`$, $`s=U^{-1/3}`$ and $`\alpha=1-s`$. Truncate $`g_0(\alpha z)`$ to degree $`L=\lceil U\rceil\le d`$, calling the result $`f`$. On $`|\theta|\le s`$, the real part of $`(1+\alpha e^{i\theta})/(1-\alpha e^{i\theta})`$ is at least $`1/(2s)`$, so the smoothed function there has magnitude at most $`4e^{-1/(2s)}`$. Outside this arc, $`|M(e^{i\theta})|\le\exp(-U\theta^2/\pi^2)`$ for $`|\theta|\le\pi`$ and $`\mu\le1/4`$. This follows from $`\log(1+x)\ge x/2`$ for $`0\le x\le1`$ and $`1-\cos\theta\ge2\theta^2/\pi^2`$. The truncation changes the supremum norm by at most $`9\alpha^{L+1}\le9e^{-sU}`$. Consequently $`\lVert fM\rVert_\infty=O(e^{-cU^{1/3}})`$ for an absolute constant $`c\gt0`$.

A bound on the sum of output coefficient magnitudes requires a further step when the flip rate shrinks with dimension. Use $`J=L+\lceil4U\rceil`$. For indices at most $`J`$, Cauchy–Schwarz and Parseval bound the sum by $`\sqrt{J+1}\lVert G\rVert_\infty`$. All input coefficients beyond $`L`$ are zero. From input weight at most $`L`$, the reported weight can exceed $`J`$ only if the total number of flips exceeds $`\lceil4U\rceil`$. The binomial flip count has mean $`d\nu\le U`$. Its probability of exceeding that cutoff is at most $`\exp(-(4\log 2-1)U)`$ by the exponential moment at base two. Multiplying by the absolute input coefficient sum gives the same bound up to a constant for the remaining output coefficients. This proves $`\lVert\Phi\Delta\rVert_1=O(e^{-c_1 U^{1/3}})`$, with a possibly smaller positive constant $`c_1`$. The factor from conversion to the coefficient norm depends on $`U`$, rather than on the full width.

To get two probability distributions, subtract $`f(1)z`$ from $`f(z)`$ so its coefficients sum to zero. This keeps coordinate zero equal to $`e^{-1}`$. The subtraction costs at most $`|f(1)|\le\lVert\Phi\Delta\rVert_1`$ in output coefficient norm. The positive and negative parts of the new coefficients have equal mass bounded by nine. Divide both by ten and add the same missing probability mass at weight one. The resulting weight distributions differ at zero by $`e^{-1}/10`$. Choose a uniformly random word conditional on each weight. The noisy word distributions stay uniform within each weight and their total variation distance is $`O(e^{-c_1 U^{1/3}})`$. Estimating the zero mass to $`a\lt e^{-1}/40`$ at failure probability $`b\lt1/2`$ distinguishes them with success at least $`1-b`$. For $`N`$ independent observations the total variation distance is at most $`N`$ times the one-sample distance. This implies $`N=\exp(\Omega(U^{1/3}))`$ as $`U`$ grows. A constant-sample floor supplies the small-$`U`$ regime.

The imported classical construction and score program concern one mass of an arbitrary distribution through bit noise. The new measurement reductions use random pair parity and orientation for the upper bound and simulate the entire adaptive pair record for the lower bound.
