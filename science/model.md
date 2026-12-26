# Model and results

One sample is one independently prepared register of $`n`$ qubits in an unknown state $`\rho`$. The state may have arbitrary classical correlations, entanglement and coherence among those qubits. All samples have the same density matrix. The verifier receives the register and uses it destructively.

Let $`X`$, $`Y`$ and $`Z`$ be the Pauli matrices. The Hermitian Clifford $`C=(X+Y)/\sqrt{2}`$ has eigenstates $`\lvert T_+\rangle=(\lvert 0\rangle+e^{i\pi/4}\lvert 1\rangle)/\sqrt{2}`$ and $`\lvert T_-\rangle=Z\lvert T_+\rangle`$. They have eigenvalues $`+1`$ and $`-1`$, respectively. Write $`P_+=(I+C)/2`$. The fidelity convention throughout is the overlap probability with the pure target.

```math
F=\mathrm{Tr}(\rho P_+^{\otimes n}), \qquad e=1-F.
```

Use $`a`$ for additive accuracy and $`b`$ for additive failure probability. The relative analysis denotes failure probability by $`\delta`$. The high-fidelity task takes a scale $`e_0`$ with $`e_0\le e\le 2e_0`$ and asks for relative error at most $`r e`$. The scale is common to the compared protocols.

## Measurement access

- **Single-qubit Pauli readout.** The verifier may choose single-site projective Pauli measurements and local Clifford gates adaptively, retain the full transcript, and process it without restrictions. Classical choices may depend on previous sites and previous samples. Initial ancillas, if used as private randomness, are uncoupled from the data. Inter-site gates and arbitrary single-qubit rotations are excluded by this access definition.
- **Paired Clifford readout.** One two-qubit Clifford layer may act across a matching of data qubits. A measurement outcome can select another Pauli basis within that pair. The circuit uses no prepared magic, additional data copies, ancillary qubits or coherent memory across samples.
- **Terminal Clifford readout on a line.** Each site holds one data qubit and local stabilizer auxiliaries initialized independently across sites. The constructive circuit uses at most two auxiliary ports per site, an ideal CNOT layer across neighboring ports, and on-site Clifford gates. Every Pauli measurement basis is chosen before the shot and every read is terminal.
- **Noisy terminal reports on a line.** Allow clean auxiliary wires and up to $`D`$ layers of neighboring gates. Every measured bit passes independently through a binary symmetric channel. A report costs one even if postprocessing discards it. The verifier may use prior batches' classical results to plan the next shot.
- **General single-batch stabilizer readout.** The infidelity converse also permits arbitrary Clifford circuits, trusted stabilizer ancillas, intermediate Pauli measurements, and classical adaptation, with one batch processed at a time and classical carryover alone. It charges a fresh batch for every attempt.

These access definitions assume ideal gates and projective measurements. The pair model adds noise to its two sequential reports. The terminal model adds noise only to simultaneous final reports and permits coding before detection. All-to-all connectivity refers to permission to execute the selected disjoint pairs concurrently. On a line the intervening routing gates are charged.

## Central results

1. **Additive fidelity.** [Random subset parity](circuit.md) gives an unbiased bounded score and uses $`O(a^{-2}\log(1/b))`$ batches. In direct connectivity it uses at most $`\lfloor n/2\rfloor`$ CNOT gates in one two-qubit layer, followed by Pauli readout and pair-local classical feedback. A single unmatched site uses a randomly selected Pauli basis.
2. **The Pauli-only boundary.** [The exact statistical reduction](local-pauli.md) identifies the worst-case risk with estimation of the all-zero mass in noisy population recovery. Its bit-flip probability is $`(1-1/\sqrt2)/2`$. At fixed sufficiently small additive accuracy and fixed confidence, the required batch count grows as $`\exp(\Theta(n^{1/3}))`$.
3. **Relative infidelity.** [Even parity and majority orientation](high-fidelity.md) give $`O((r^2e_0)^{-1}\log(1/\delta))`$ batches once $`n`$ is sufficiently large of order $`r^{-1}\log(1/(r e_0))`$. For fixed relative accuracy below one-third and fixed confidence, a field-conjugate pair of endpoint states gives a complementary lower bound of order $`\max\{e_0^{-1},2^{-3n}e_0^{-2}\}`$. This yields quadratic scaling at fixed $`n`$ and a logarithmic batch-size scale for the change to inverse-infidelity sampling.
4. **Implementation costs.** [Line routing](connectivity.md) uses a linear number of adjacent entangling gates on every additive shot and logarithmic depth with high probability. [Readout correction](readout-noise.md) preserves the parity score's mean under independent calibrated report flips, at a variance cost that depends on the cumulative noise over the measured pairs.
5. **Optimal additive cost with noisy pairs.** For independent paired report flips $`p,q`$ and bounded-contrast singletons, [random matching and full-record simulation](noisy-pair-frontier.md) give $`\log(2+N_*)=\Theta(1+[n(p+q)]^{1/3})`$ at fixed sufficiently small additive error and fixed confidence. The receiver uses one layer of disjoint CNOTs. The converse covers arbitrary disjoint two-qubit Clifford blocks, one destructive Pauli report per output, and classical adaptation.
6. **Terminal fidelity on a line.** [Bell-link readout](terminal-line-fidelity.md) attains $`O(a^{-2}\log(2/b))`$ batches with one cross-site CNOT layer and ideal terminal reports. With zero cross-site layers, local stabilizer ancillas preserve the single-qubit Pauli lower bound.
7. **Total terminal reports.** With fixed positive independent flip rate below one half and $`1\le D\le\log_2 n`$, [local gathering and block coding](report-depth.md) give the optimal $`\Theta(n\log n/D)`$ report count over a bounded number of shots at fixed small additive error and confidence above one half. A random single defect proves necessity even for nonuniform detector placement, unrestricted local unitaries and adaptive classical processing across shots.

The copies in these statements are whole registers, so $`N`$ shots consume $`nN`$ factory outputs. The one-layer improvement concerns the number of repeated batch preparations. The ideal paired circuit has linear gate, measurement and classical processing cost per shot. The terminal coded circuit can use logarithmic local width at a block endpoint and has its own gate and decoding costs. The noisy paired receiver precomputes its score from a classical linear program. In the high-fidelity regime, the majority measurement extracts orientation from sites withheld from the parity readout, which is why the batch must have room for both operations.

See [related work](../references/RELATED_WORK.md) for the distinction between this estimator, fidelity-witness guarantees, and existing dimension-independent copy costs under fan-out. See the [finite checks](../verification/README.md) for reproducible examples.
