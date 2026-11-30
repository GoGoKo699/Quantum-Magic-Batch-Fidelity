# Pair readout on a nearest-neighbor line

Place the $`n`$ input qubits on line sites $`1,\ldots,n`$. Assume ideal adjacent CNOTs in the required orientations, ideal single-qubit basis changes and readouts, and classical feedforward from each target to its measured control. If only one orientation of CNOT is native on an edge, Hadamards on both qubits before and after convert its orientation. The two-qubit counts below use one adjacent CNOT per inverted-direction gate. An inverted-direction CNOT uses four additional Hadamards in two one-qubit layers.

The routing below uses the data register alone. A site with auxiliary ports also admits a [terminal additive-fidelity measurement](terminal-line-fidelity.md) with one cross-site layer. It prepares Bell links and recovers its checks from a single terminal record.

## Route consecutive selected sites

List the sites in the sampled subset as $`s_1\lt \cdots\lt s_m`$. Pair $`(s_1,s_2),(s_3,s_4),\ldots`$ and keep $`s_m`$ as a singleton when $`m`$ is odd. For each pair $`(i,j)`$, move the qubit at $`i`$ right to position $`j-1`$ with $`j-i-1`$ adjacent SWAPs, then apply the CNOT from its new location to $`j`$. The closed intervals $`[i,j]`$ of the pairs are disjoint. Each interval can therefore perform its SWAPs in parallel with the other intervals, and all pair CNOTs fit into one final entangling layer.

The SWAPs permute input tensor factors. The target and control measurements use the new physical locations of the original logical labels. The pullback of their joint effects through this permutation equals the desired pair effects at the original logical sites, tensored with the identity on omitted labels. Intermediate sites may contain arbitrary unknown data, including qubits entangled with either endpoint or with an external reference. Routing uses the existing line sites and no initialized work qubits. The protocol consumes the batch, so it can leave measured sites and other labels in their routed positions.

With $`q=\lfloor m/2\rfloor`$, pair distances $`d_k=j_k-i_k`$, and $`D=\max_k d_k`$ when a pair exists, exact per-shot bounds are

```math
\begin{aligned}
\#\mathrm{SWAP} &= \sum_{k=1}^{q}(d_k-1)\le n-2q,\\
\#\text{adjacent CNOTs} &=3\sum_{k=1}^{q}(d_k-1)+q,\\
\text{two-qubit depth} &\le 3(D-1)+1.
\end{aligned}
```

The adjacent-CNOT count expands each SWAP into three adjacent CNOTs. The depth bound uses sequential SWAPs within each pair interval and parallel SWAPs across intervals. For $`q=0`$, both the entangling count and depth are zero. The local readout count remains $`m`$, with one target-readout round and one conditional control-readout round for the pairs. The singleton can be read during either round. Classical routing and outcome processing take $`O(n)`$ work when labels and positions are tracked in arrays. Local basis changes and the measurement and feedforward latencies add to the two-qubit depth in a timed implementation.

## Depth under uniform subset sampling

The additive method draws independent fair membership bits. A pair at distance strictly greater than an integer $`\ell\ge1`$ requires a run of at least $`\ell`$ consecutive omitted sites between its endpoints. Any specified run of length $`\ell`$ has probability $`2^{-\ell}`$. A union bound over start sites gives

```math
\Pr(D\gt \ell)\le n2^{-\ell}.
```

Set $`D=0`$ for draws with no pairs. Over $`N`$ additive shots, take $`\ell=\lceil\log_2(nN/\eta)\rceil`$, for $`0\lt \eta\lt 1`$. With probability at least $`1-\eta`$, every shot uses two-qubit depth at most $`3\ell-2`$ or zero when it has no pair. The gate count is linear in $`n`$ on every draw, including rare large gaps. The per-shot depth can be linear in $`n`$ in the worst case. The fidelity concentration and depth bound together give probability at least $`1-b-\eta`$ for attaining the requested additive accuracy and staying within this depth on every shot.

## Routing a relative-accuracy shot

The [high-fidelity method](high-fidelity.md) withholds a uniform $`k`$-site sign-check set $`A`$ and chooses a uniform even subset $`S`$ from its complement. Route the pairs in $`S`$ as above and track the physical positions of the sign-check labels. A routing SWAP may move one of those labels. Read the sign-check qubits at their tracked positions, independently choosing $`X`$ or $`Y`$. The sign check and pair readout then act on their intended disjoint logical supports. The nearest-neighbor implementation uses at most $`3n`$ adjacent CNOTs and $`|A|+|S|\le n`$ local readouts per shot.

The longest-gap estimate also extends to these draws. For a specified line interval $`J`$ of $`\ell`$ sites, conditioning fair subset bits on even parity increases an event's probability by at most two when $`n\gt k`$. Conditional on $`A`$ this gives

```math
\Pr(S\cap J=\varnothing\mid A)\le 2^{1-\ell+|A\cap J|}.
```

For any $`t`$ specified sites, the probability that they all lie in a uniform $`k`$-subset is at most $`(k/n)^t`$. Expanding $`2^{|A\cap J|}=\prod_{i\in J}(1+\mathbf 1_{i\in A})`$ and averaging gives $`\mathbb E[2^{|A\cap J|}]\le(1+k/n)^\ell`$. Taking the union bound over intervals yields

```math
\Pr(D\gt \ell)\le 2n\left(\frac{1+k/n}{2}\right)^\ell.
```

For $`k/n\le c\lt 1`$ with fixed $`c`$, the two-qubit depth is again $`O(\log(nN/\eta))`$ simultaneously across $`N`$ shots with probability at least $`1-\eta`$. This is an ideal logical-gate statement. Physical errors on routed paths require a calibrated error model.
