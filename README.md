# Quantum Magic Batch Fidelity

**How many batches does it take to measure the global fidelity of a magic-state factory?** A batch of individually good magic states can still have correlated errors. This project estimates the overlap of a supplied batch with the full product target using Clifford gates and Pauli readout.

| Readout on each batch | Copies at fixed small additive error and fixed confidence |
|---|---:|
| Adaptive single-qubit Pauli readout | $`\exp(\Theta(n^{1/3}))`$ |
| Ideal disjoint CNOT layer with pair-local feedforward | $`O(1)`$ |
| Same pair access with independent report flips $`p,q`$ | $`\exp\!\big(\Theta(1+[n(p+q)]^{1/3})\big)`$ |

The paired circuit samples a random subset of the batch, matches the selected sites, and measures one signed parity per pair. A single Pauli readout handles an unmatched site. The product score is unbiased for global fidelity and has magnitude at most $`\sqrt{2}`$. One batch is consumed per shot, with at most $`\lfloor n/2\rfloor`$ CNOTs and no ancillary qubits. The one-layer count assumes direct connectivity between the chosen pairs.

With calibrated report flips, randomly matching nearly the entire batch and keeping one orientation read gives a matching additive copy bound. The bounded-cost regime requires a bounded cumulative report error $`n(p+q)`$. The converse accepts both reports and allows adaptive choices within one layer of disjoint two-qubit Clifford blocks. [Proof and resource account](science/noisy-pair-frontier.md)

Near unit fidelity, the relevant quantity is the infidelity $`e`$. Given the infidelity scale, at fixed relative error below one-third and fixed confidence, a batch of logarithmic size in $`1/e`$ is sufficient for $`O(1/e)`$ copies. At any fixed batch size, even arbitrary adaptive stabilizer measurements on individual batches can require $`\Omega(e^{-2})`$ copies. The two regimes are connected by a parity measurement that detects mixed magic-basis signs and a local majority measurement that distinguishes the two uniform signs.

## Read the science

| Question | Account |
|---|---|
| What fidelity and resources are measured? | [Model and results](science/model.md) |
| Which gates and measurements produce the score? | [The paired circuit](science/circuit.md) |
| Why does the single-qubit Pauli baseline grow with batch size? | [Noisy population recovery](science/local-pauli.md) |
| When can small infidelity be measured with relative accuracy? | [The high-fidelity regime](science/high-fidelity.md) |
| What changes on a nearest-neighbor line? | [Connectivity costs](science/connectivity.md) |
| What is the sharp additive cost under calibrated report flips? | [Noisy pair frontier](science/noisy-pair-frontier.md) |
| How do report flips affect relative infidelity? | [Readout noise](science/readout-noise.md) |
| Which ingredients and comparison results come from prior work? | [Related work](references/RELATED_WORK.md) and [bibliography](references/references.bib) |

## Learn the project

The educational anchor is **John Watrous, *The Theory of Quantum Information* (2018)**. The [Watrous bridge](learning/WATROUS_BRIDGE.md) connects the book's measurement and state-discrimination framework to the paired circuit and its statistical limits. The [30-milestone map](learning/MILESTONES.md) follows the argument from projective measurements through noisy readout and the batch-size crossover. The [LLM reading guide](llms.txt) links reader questions to the relevant proofs and checks.

## Reproduce the finite checks

```bash
python3 -B verification/check_magic_batch.py
```

The [verification guide](verification/README.md) also gives the command for the noisy-pair simulator and parity-weight score checks. The proofs establish the asymptotic statements.

## Scope

The copy bounds assume independent preparations of the same unknown batch state. They allow arbitrary correlations and coherence within each batch. The ideal separation and the noisy frontier use different readout contracts. The noisy frontier allows one destructive Pauli read per site after ideal gates, with independent calibrated report flips and a bounded-contrast singleton option. Hardware routing and relative-precision readout costs are discussed in their respective accounts.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
