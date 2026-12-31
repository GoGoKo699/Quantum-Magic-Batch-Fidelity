# Project understanding map

The **12 background milestones** connect the batch state to measurement effects, sampling accuracy and the allowed operations. The **18 narrative milestones** develop the paired estimator, the local-Pauli comparison, implementation costs and the relative-precision regime. Each milestone has one worked relationship and one application question. The [Watrous bridge](WATROUS_BRIDGE.md) gives focused textbook readings and notation.

## Route through the project

| Milestones | Connection |
| --- | --- |
| [M01](#m01-a-batch-and-its-repetitions)–[M08](#m08-gates-before-measurements) | Batch states and quantum measurements |
| [M09](#m09-binary-symmetric-channels)–[M12](#m12-the-access-and-accuracy-contract) | Classical sampling and the access contract |
| [M13](#m13-a-random-subset-realizes-the-projector)–[M18](#m18-the-additive-estimator-end-to-end) | The exact paired estimator |
| [M19](#m19-a-full-noisy-sign-vector-from-local-pauli-reads)–[M23](#m23-calibration-and-readout-costs) | The local-Pauli converse and device costs |
| [M24](#m24-absolute-and-relative-precision)–[M29](#m29-batch-size-and-the-relative-precision-transition) | Relative precision near the ideal batch |
| [M30](#m30-the-complete-benchmark) | What the results transfer |

## Background and preliminaries

### M01 A batch and its repetitions

**Central question.** What physical object is sampled in one run?

**Understanding target.** Distinguish sites within a register from repeated preparations of the register.

**Prerequisites.** None within this map.

**Revise.** Each run receives a register, or group of qubits, described by a state ρ. The i.i.d. model means that each register has the same state and is prepared independently of all the others.

**Learn.** Sites within each of those factors can share correlations. Independence across runs is what makes a sample-mean error bound possible.

**Test.** Two fresh registers each contain a correlated three-qubit state. What is the i.i.d. unit?

- A. A single qubit
- B. A correlated pair of sites
- C. The three-qubit register
- D. The six-qubit aggregate

**Canonical sources.** [Scientific model](../science/model.md).

### M02 Pure target and overlap

**Central question.** What event does global fidelity measure?

**Understanding target.** Interpret squared pure-state fidelity as an ideal acceptance probability.

**Prerequisites.** [M01](#m01-a-batch-and-its-repetitions).

**Revise.** A projector onto a unit vector accepts the vector with probability one and any orthogonal vector with probability zero.

**Learn.** The global projector accepts the entire target vector. For a mixture of preparations, its acceptance probability is the weighted average of their acceptance probabilities.

**Test.** A source mixes the ideal batch on 70% of runs with a batch orthogonal to it on the other runs. What is the global fidelity?

- A. 0.30
- B. 0.49
- C. 0.91
- D. 0.70

**Canonical sources.** [Scientific model](../science/model.md).

### M03 The equatorial magic-state axis

**Central question.** Why does the target have a useful two-outcome observable?

**Understanding target.** Identify the target and its orthogonal partner as the two signs of C.

**Prerequisites.** [M02](#m02-pure-target-and-overlap).

**Revise.** The observable C = (X + Y)/√2 has eigenvalues +1 and −1. The state T₊ has eigenvalue +1 and T₋ has eigenvalue −1.

**Learn.** The operator (I + C)/2 is one on T₊ and zero on T₋. It represents the local ideal pass event that builds the batch projector.

**Test.** What is the expectation of (I − C)/2 on T₊?

- A. Zero
- B. One
- C. ½
- D. −1

**Canonical sources.** [Scientific model](../science/model.md), [Paired circuit and additive estimate](../science/circuit.md).

### M04 Product projectors and reductions

**Central question.** Why does a global target need joint information?

**Understanding target.** Separate fidelity of the batch from the fidelities of its reductions.

**Prerequisites.** [M02](#m02-pure-target-and-overlap), [M03](#m03-the-equatorial-magic-state-axis).

**Revise.** The target projector passes exactly the all-positive sign string. Local projectors report the sign at their own site. The product of local probabilities is a joint probability for independent signs.

**Learn.** The batch model permits correlated sign strings, so a product target alone gives no independence promise about the data.

**Test.** Batch A is equally often ++ or −−. Batch B is equally often +− or −+. Which has higher global fidelity?

- A. Batch B
- B. Batch A
- C. The same fidelity
- D. The marginal statistics are too different to compare

**Canonical sources.** [Scientific model](../science/model.md).

### M05 Diagonal weights and coherences

**Central question.** Which parts of the density operator influence the target overlap?

**Understanding target.** Locate fidelity in the product C-basis diagonal while permitting arbitrary coherences.

**Prerequisites.** [M03](#m03-the-equatorial-magic-state-axis), [M04](#m04-product-projectors-and-reductions).

**Revise.** In a measurement basis, each diagonal entry of the density operator gives the probability of its basis label. Coherences are off-diagonal entries.

**Learn.** Any effect that is diagonal in the same basis has a mean determined by those probabilities. The fidelity projector has a single nonzero diagonal entry in the product C basis.

**Test.** Two states differ only by coherences in the product C basis. Which conclusion follows?

- A. They are identical states
- B. They give the same probabilities for every Pauli circuit
- C. They have the same global fidelity
- D. They have opposite global fidelities

**Canonical sources.** [Scientific model](../science/model.md), [Single-qubit Pauli comparison](../science/local-pauli.md).

### M06 Two-outcome Pauli measurements

**Central question.** How does a single-site sign encode an expectation?

**Understanding target.** Relate a Hermitian observable A with eigenvalues ±1 to its two measurement effects.

**Prerequisites.** [M03](#m03-the-equatorial-magic-state-axis).

**Revise.** The probability of each eigenvalue is the expectation of its projector. For eigenvalues ±1 the mean of the outcome sign is the positive probability minus the negative probability.

**Learn.** Conversely, the positive probability is half of one plus the sign mean. This will quantify the information in a local X or Y read.

**Test.** A Pauli observable has mean −½. What is the probability of a positive outcome?

- A. ¾
- B. ¼
- C. ½
- D. −½

**Canonical sources.** [Paired circuit and additive estimate](../science/circuit.md), [Single-qubit Pauli comparison](../science/local-pauli.md).

### M07 POVMs and classical scoring

**Central question.** How can several raw outcomes contribute to one observable?

**Understanding target.** Translate random choices and score functions into an operator mean.

**Prerequisites.** [M05](#m05-diagonal-weights-and-coherences), [M06](#m06-two-outcome-pauli-measurements).

**Revise.** An effect Eᵢ gives the probability of outcome i by taking its trace against the state. Multiplying each effect by its assigned number and summing gives the mean-score operator.

**Learn.** Grouping multiple records under the same score adds their effects. Weighted scores can produce an unbiased mean even when the score itself leaves the physical probability range.

**Test.** In a two-record measurement, both records get score 1. What mean-score operator results?

- A. The projector onto the positive record
- B. The difference of the effects
- C. The maximally mixed state
- D. The identity operator

**Canonical sources.** [Paired circuit and additive estimate](../science/circuit.md).

### M08 Gates before measurements

**Central question.** How can a simple measured operator represent a different input observable?

**Understanding target.** Use unitary conjugation to move an output measurement back to the input.

**Prerequisites.** [M06](#m06-two-outcome-pauli-measurements), [M07](#m07-povms-and-classical-scoring).

**Revise.** Sending a state through U and then measuring A gives the same expectation as measuring the input observable U†AU. A CNOT copies the computational control bit into the target by adding it modulo two.

**Learn.** Thus a Z read on the target of a CNOT can extract a parity of the input computational bits. This measurement can select a subsequent basis.

**Test.** For input computational bits 1 and 1, with the first as control, what target bit is measured directly after CNOT?

- A. 0
- B. 1
- C. An unbiased random bit
- D. It depends on the fidelity

**Canonical sources.** [Paired circuit and additive estimate](../science/circuit.md).

### M09 Binary symmetric channels

**Central question.** What does an unbiased bit-flip model preserve?

**Understanding target.** Interpret an independent binary symmetric channel as a full conditional distribution.

**Prerequisites.** [M06](#m06-two-outcome-pauli-measurements).

**Revise.** A binary symmetric channel with flip probability η independently changes each input sign with probability η. The conditional expected output sign is the input sign multiplied by 1 − 2η.

**Learn.** Conditional independence of the flips still permits arbitrary correlations among the input signs. With η = ½ the output has no sign information.

**Test.** A fixed but unknown input sign is read with flip probability ¼. Which conditional mean can occur?

- A. Zero only
- B. One only
- C. Either +½ or −½
- D. Either +¼ or −¼

**Canonical sources.** [Single-qubit Pauli comparison](../science/local-pauli.md), [Readout-noise model](../science/readout-noise.md).

### M10 Bounded scores and concentration

**Central question.** What controls copies for an independent sample mean?

**Understanding target.** Connect score range, additive accuracy and failure probability.

**Prerequisites.** [M01](#m01-a-batch-and-its-repetitions), [M07](#m07-povms-and-classical-scoring), [M09](#m09-binary-symmetric-channels).

**Revise.** An unbiased score has the desired expectation. For bounded independent scores, Hoeffding's bound on the required sample count is proportional to the square of the support interval's width at fixed accuracy and confidence.

**Learn.** If that width is independent of n, the copy bound at fixed accuracy and confidence can be independent of n even when each run uses more gates.

**Test.** Two unbiased bounded scores are used on independent runs. One has range width 2 and the other width 4. How do their Hoeffding-based copy bounds compare at the same accuracy and confidence?

- A. The wider score has half the bound
- B. Their bounds are equal
- C. The wider score has twice the bound
- D. The wider score has four times the bound

**Canonical sources.** [Paired circuit and additive estimate](../science/circuit.md).

### M11 Simulation and distinguishability

**Central question.** How does a simulated measurement record transfer a lower bound?

**Understanding target.** Identify the direction of a statistical comparison between access models.

**Prerequisites.** [M07](#m07-povms-and-classical-scoring), [M09](#m09-binary-symmetric-channels), [M10](#m10-bounded-scores-and-concentration).

**Revise.** If a record B can be generated from A using a known randomized map independent of the unknown input, any estimator fed B can also run on A by applying that map first.

**Learn.** A lower bound for the more informative experiment A therefore constrains procedures using B. The classical minimax equivalence uses simulations in both directions on their stated domains. The terminal converse gives a tester a table of coupled ideal outcomes. Discarding the table simulates the actual noisy record, so the tester bounds what the verifier can learn.

**Test.** A can simulate B. Every estimator using A needs at least 100 samples for a given task. What follows for B?

- A. It needs at least 100 samples
- B. It needs exactly 100 samples
- C. It can need at most 100 samples
- D. Its copy cost is unrelated

**Canonical sources.** [Single-qubit Pauli comparison](../science/local-pauli.md), [High-fidelity analysis](../science/high-fidelity.md), [Ideal record coupling](../science/report-depth.md#a-common-table-of-ideal-outcomes).

### M12 The access and accuracy contract

**Central question.** What must stay fixed when comparing the two measurement models?

**Understanding target.** State the shared target, worst-case input class, error metric and allowed operations.

**Prerequisites.** [M04](#m04-product-projectors-and-reductions), [M08](#m08-gates-before-measurements), [M10](#m10-bounded-scores-and-concentration), [M11](#m11-simulation-and-distinguishability).

**Revise.** Both models receive one fresh batch at a time. The local model uses single-qubit projective Pauli measurements and classical decisions. The paired model permits one layer of disjoint CNOTs with local basis feedback.

**Learn.** The relevant cost is whole-batch copies at a specified additive tolerance and failure probability. Two-qubit gate depth, routing, and report error are separate implementation costs.

**Test.** Which change crosses from the single-qubit model to paired quantum access?

- A. Keeping every local sign
- B. Choosing later Pauli settings from earlier signs
- C. Applying a CNOT between two data sites
- D. Averaging scores over more batches

**Canonical sources.** [Scientific model](../science/model.md), [Single-qubit Pauli comparison](../science/local-pauli.md), [Paired circuit and additive estimate](../science/circuit.md).

## Narrative and innovation

### M13 A random subset realizes the projector

**Central question.** How can a circuit sample a sum with exponentially many terms?

**Understanding target.** Convert the product projector into uniform subset sampling.

**Prerequisites.** [M03](#m03-the-equatorial-magic-state-axis), [M07](#m07-povms-and-classical-scoring), [M10](#m10-bounded-scores-and-concentration).

**Revise.** Each factor (I + C)/2 is the equal-weight average of I and C. Multiplying the factors gives one tensor term for each subset of sites carrying C.

**Learn.** Independent fair membership choices draw these subsets uniformly. The identity term corresponds to the empty subset and gives a deterministic score of one.

**Test.** In a three-qubit batch, what is the probability of drawing the subset containing exactly sites 1 and 3?

- A. 1/8
- B. 1/3
- C. 1/4
- D. 1/2

**Canonical sources.** [Paired circuit and additive estimate](../science/circuit.md).

### M14 The paired observable

**Central question.** Why does pairing two sites give a bounded exact score?

**Understanding target.** Identify the effective observable generated by a single CNOT and a conditional local basis.

**Prerequisites.** [M07](#m07-povms-and-classical-scoring), [M08](#m08-gates-before-measurements), [M13](#m13-a-random-subset-realizes-the-projector).

**Revise.** The desired input observable for one pair is C ⊗ C. After a CNOT its decoded form is Y on the control in the target +Z sector and X on the control in the target −Z sector.

**Learn.** The two target projectors have orthogonal support. Measuring the target first and using its sign to pick a basis realizes both blocks in one two-outcome score.

**Test.** Suppose the decoded pair is in the target −Z sector. Which rule measures the corresponding block?

- A. Measure Y on the target
- B. Measure X on the control
- C. Measure Y on the control
- D. Use the target sign by itself

**Canonical sources.** [Paired circuit and additive estimate](../science/circuit.md).

### M15 Parity and the post-measurement branch

**Central question.** Which information should be kept from the parity check?

**Understanding target.** Separate the branch selector from the reported pair eigenvalue.

**Prerequisites.** [M08](#m08-gates-before-measurements), [M14](#m14-the-paired-observable).

**Revise.** The CNOT target Z sign selects the control measurement. The subsequent control sign is the score for that trial.

**Learn.** Both target sectors contribute to the effective observable. Keeping only one sector changes the observable and introduces a success condition.

**Test.** A target reports +Z and the selected control measurement returns −1. What score does the pair contribute?

- A. −1
- B. A discarded shot
- C. A score of +1
- D. A score of zero

**Canonical sources.** [Paired circuit and additive estimate](../science/circuit.md).

### M16 The leftover singleton

**Central question.** How is an odd number of selected sites handled?

**Understanding target.** Recover the singleton's expectation with a single scale factor.

**Prerequisites.** [M03](#m03-the-equatorial-magic-state-axis), [M06](#m06-two-outcome-pauli-measurements), [M13](#m13-a-random-subset-realizes-the-projector), [M14](#m14-the-paired-observable).

**Revise.** Choose X or Y with equal probability on the unpaired site. Rescale its measured sign by √2, so the mean is the expectation of C.

**Learn.** All other selected sites use exact pair measurements and contribute factors of magnitude one. The scaling cost occurs at most once for the whole batch.

**Test.** A subset contains seven sites. What is the largest magnitude of its score?

- A. 1
- B. 2
- C. √2
- D. (√2)⁷

**Canonical sources.** [Paired circuit and additive estimate](../science/circuit.md).

### M17 Multiplying scores on a correlated batch

**Central question.** Why does local pairing work on an entangled input?

**Understanding target.** Relate a product of outcomes to a tensor-product observable without assuming factorized data.

**Prerequisites.** [M04](#m04-product-projectors-and-reductions), [M07](#m07-povms-and-classical-scoring), [M14](#m14-the-paired-observable), [M16](#m16-the-leftover-singleton).

**Revise.** When measurements act on disjoint pairs, their joint effects are tensor products. Their probabilities are computed by tracing the joint effect against the full state.

**Learn.** Weighting each joint outcome by the product of its local scores gives the tensor product of their mean-score operators. The expectation retains all input correlations.

**Test.** Two pair signs always agree and are individually unbiased. What is the mean of their product?

- A. Zero
- B. One half
- C. Undefined
- D. One

**Canonical sources.** [Paired circuit and additive estimate](../science/circuit.md), [Scientific model](../science/model.md).

### M18 The additive estimator end to end

**Central question.** How do resources and accuracy combine in one complete run?

**Understanding target.** Account for the fresh batch, entangling layer, readouts, classical score and sample count.

**Prerequisites.** [M10](#m10-bounded-scores-and-concentration), [M13](#m13-a-random-subset-realizes-the-projector), [M14](#m14-the-paired-observable), [M16](#m16-the-leftover-singleton), [M17](#m17-multiplying-scores-on-a-correlated-batch).

**Revise.** A complete run samples a subset, pairs its selected sites, measures each pair in parallel when the endpoints are directly connected, and multiplies the signed outcomes. Its bounded score has expectation F after averaging the subset choice.

**Learn.** Averages of independent scores give additive accuracy using a number of batches independent of n at fixed precision. Per-batch gate count can still grow linearly with n.

**Test.** A device doubles n while keeping direct access to all selected pairs and the same accuracy. Which worst-case upper bound may double?

- A. The maximum CNOT count per batch
- B. The score magnitude
- C. The required number of entangling layers
- D. The failure probability

**Canonical sources.** [Paired circuit and additive estimate](../science/circuit.md), [Nearest-neighbor implementation](../science/connectivity.md).

### M19 A full noisy sign vector from local Pauli reads

**Central question.** How do legal single-qubit measurements give a classical channel?

**Understanding target.** Derive a noisy sample of the entire C-basis label distribution.

**Prerequisites.** [M05](#m05-diagonal-weights-and-coherences), [M06](#m06-two-outcome-pauli-measurements), [M09](#m09-binary-symmetric-channels), [M11](#m11-simulation-and-distinguishability).

**Revise.** For an X or Y read chosen with equal probability, retaining the sign only gives effects (I ± C/√2)/2. On a C eigenstate the output equals its sign except for a fixed flip probability η.

**Learn.** Independent basis choices at all sites give a product of effects diagonal in the C basis. The true sign labels can be correlated while the added flips remain conditionally independent.

**Test.** If the unknown input is a superposition of ++ and −− in the C basis, how is the local sign vector distributed?

- A. Exactly as a classical mixture of those labels passed through independent flips
- B. As independent clean signs with the same marginals
- C. As a noiseless sample in the C basis
- D. As a uniform vector for every such input

**Canonical sources.** [Single-qubit Pauli comparison](../science/local-pauli.md).

### M20 Simulating adaptive Pauli decisions

**Central question.** Can adaptive setting choices reveal more on the hard inputs?

**Understanding target.** Simulate the complete local transcript from one noisy vector per diagonal batch.

**Prerequisites.** [M09](#m09-binary-symmetric-channels), [M11](#m11-simulation-and-distinguishability), [M12](#m12-the-access-and-accuracy-contract), [M19](#m19-a-full-noisy-sign-vector-from-local-pauli-reads).

**Revise.** On a diagonal input, the first local X or Y read at an untouched site can be supplied by its noisy sign. A first Z read is fair and independent of its unknown sign. Once a projective read occurs, its site is in the known eigenstate labeled by that read.

**Learn.** A simulator can track the post-measurement state at each touched site and follow choices driven by previous outputs. All outputs can be kept without defeating the simulation.

**Test.** The protocol measures Z first at a site, then X at the same site. Where does the subsequent X outcome come from?

- A. The unused noisy input sign for that site
- B. A second independent batch
- C. A local draw from the known Z eigenstate
- D. The global target projector

**Canonical sources.** [Single-qubit Pauli comparison](../science/local-pauli.md).

### M21 The single-coordinate minimax rate

**Central question.** Which classical problem decides copy complexity?

**Understanding target.** Transfer the single-mass noisy population recovery theorem to worst-case batch fidelity.

**Prerequisites.** [M10](#m10-bounded-scores-and-concentration), [M11](#m11-simulation-and-distinguishability), [M19](#m19-a-full-noisy-sign-vector-from-local-pauli-reads), [M20](#m20-simulating-adaptive-pauli-decisions).

**Revise.** The unknown C-basis distribution has no promise of sparsity or independence. Global fidelity is its mass at the all-positive string. Population recovery estimates that entry from records with a fixed independent binary flip at each coordinate.

**Learn.** One reduction gives a local readout algorithm for every input. The converse simulates every allowed local protocol on diagonal inputs that realize all such distributions. Together they identify the minimax experiment and its fixed-accuracy stretched-exponential rate.

**Test.** Would an algorithm valid only for independent input signs settle the worst-case comparison?

- A. Yes, because the added bit flips are independent
- B. Yes, because the target is a product vector
- C. No, because correlated diagonal inputs remain allowed
- D. No, because Pauli outcomes cannot be stored classically

**Canonical sources.** [Single-qubit Pauli comparison](../science/local-pauli.md), [Related work](../references/RELATED_WORK.md).

### M22 Routing paired measurements on a line

**Central question.** How do sparse connections and auxiliary ports change the circuit depth?

**Understanding target.** Translate the disjoint-pair rule into nearest-neighbor gates and see how Bell links give a terminal measurement of the same additive fidelity.

**Prerequisites.** [M08](#m08-gates-before-measurements), [M13](#m13-a-random-subset-realizes-the-projector), [M14](#m14-the-paired-observable), [M18](#m18-the-additive-estimator-end-to-end).

**Revise.** On a line, pair successive selected sites in position order. The intervals between endpoints of these pairs are disjoint. Swap along each interval to bring the endpoints together, apply its CNOT and read the two qubits at their tracked positions.

**Learn.** The gate count adds interval lengths. The parallel depth depends on the longest interval. Fair independent subset selection yields a logarithmic longest gap with high probability. With auxiliary ports, prepare Bell pairs across the occupied span in one cross-site layer. The terminal reports recover a relative $`Z`$ sign for each pair of consecutive selected sites and one equatorial sign across the subset. Reconstruct the relative signs for selected sites $`1,3,5`$ when the two decoded checks report $`-1`$ and $`+1`$, using $`z_1=1`$. Before detection, up to three intended reports per site can travel to a block endpoint. Three serialized SWAPs cost nine neighboring CNOT layers per step, so the original Bell layer plus nine further layers can gather blocks of two sites.

**Test.** If one shot has disjoint routing intervals of lengths 2 and 8, which quantity governs the parallel routing depth?

- A. The sum 10
- B. The number of intervals
- C. The shortest interval
- D. The length 8

**Canonical sources.** [Nearest-neighbor implementation](../science/connectivity.md), [Terminal line fidelity](../science/terminal-line-fidelity.md), [Watrous §6.3.1](https://jhwatrous.github.io/TQI.6.pdf).

### M23 Calibration and readout costs

**Central question.** What changes when a verifier can protect its detector reports before measurement?

**Understanding target.** Separate the batch count of the noisy pair circuit from the report count of a coded terminal circuit.

**Prerequisites.** [M09](#m09-binary-symmetric-channels), [M10](#m10-bounded-scores-and-concentration), [M11](#m11-simulation-and-distinguishability), [M17](#m17-multiplying-scores-on-a-correlated-batch), [M18](#m18-the-additive-estimator-end-to-end), [M22](#m22-routing-paired-measurements-on-a-line).

**Revise.** An independent symmetric flip of a recorded sign multiplies its mean by a known visibility between zero and one. For independent flips, the attenuation of a product of signs is the product of their visibilities.

**Learn.** A flipped branch selector can choose the wrong basis. Inverse correction restores the product mean at a variance cost. For additive fidelity, a random matching and an orientation read instead reduce the target to a parity-vector mass with at most $`1/n`$ matching bias. A bounded score estimates that mass. A stochastic simulation of the full two-report channel gives the converse. With one read per paired output the best copy cost stays bounded precisely when $`n(p+q)`$ stays bounded.

The terminal circuit allows extra reports. At depth $`D`$, one detector can see defects at no more than $`2D+1`$ input sites. A uniformly random defect on each fresh batch forces order $`n\log n/D`$ reports at bounded batch count for depths from one through $`\log_2 n`$. Coding neighboring labels together before detection achieves this cost. Verify that quadrupling the width from $`2^{10}`$ to $`2^{12}`$ while taking $`D=\log_2 n`$ multiplies the expression by four.

**Test.** In the paired model with one read per output, suppose each report error is $`n^{-1/2}`$. What does the minimax result say at fixed additive tolerance?

- A. The batch count stays bounded.
- B. The logarithm of the batch count grows on the scale $`n^{1/6}`$.
- C. Inverting the mean contrast proves bounded variance.
- D. The relative-infidelity result determines the answer.

**Canonical sources.** [Noisy pair frontier](../science/noisy-pair-frontier.md), [Readout-noise correction](../science/readout-noise.md), [Report count and depth](../science/report-depth.md).

### M24 Absolute and relative precision

**Central question.** What changes as the target infidelity becomes small?

**Understanding target.** Translate relative precision on infidelity into an additive target and identify the relevant scale.

**Prerequisites.** [M02](#m02-pure-target-and-overlap), [M10](#m10-bounded-scores-and-concentration), [M18](#m18-the-additive-estimator-end-to-end).

**Revise.** Infidelity is e = 1 − F. Reporting e with relative error r asks for absolute error no larger than re.

**Learn.** A fixed additive-fidelity guarantee alone gives no fixed relative error as e tends to zero. The high-fidelity estimator uses a reference interval for e to choose its sampling parameters.

**Test.** For e = 0.001 and r = 0.1, how much absolute error is allowed?

- A. 0.0001
- B. 0.001
- C. 0.01
- D. 0.1

**Canonical sources.** [High-fidelity analysis](../science/high-fidelity.md).

### M25 Averaging even subsets

**Central question.** What does an even parity average distinguish?

**Understanding target.** Recognize the two constant sign strings that survive an even-character average.

**Prerequisites.** [M13](#m13-a-random-subset-realizes-the-projector), [M14](#m14-the-paired-observable), [M17](#m17-multiplying-scores-on-a-correlated-batch), [M24](#m24-absolute-and-relative-precision).

**Revise.** The sign of a selected subset is the product of its labels. Taking every even subset gives sign +1 on a constant string.

**Learn.** On a mixed string, choose two sites of opposite sign. Toggling both sites pairs every even subset with a distinct one of opposite product, canceling its contribution.

**Test.** What is the average even-subset product for the sign string +−−?

- A. −1
- B. 0
- C. ½
- D. 1

**Canonical sources.** [High-fidelity analysis](../science/high-fidelity.md).

### M26 Withholding sites to read the overall sign

**Central question.** How does the scheme tell all-positive from all-negative?

**Understanding target.** Use bounded noisy orientation samples and a separate exact even parity on the complement.

**Prerequisites.** [M09](#m09-binary-symmetric-channels), [M19](#m19-a-full-noisy-sign-vector-from-local-pauli-reads), [M24](#m24-absolute-and-relative-precision), [M25](#m25-averaging-even-subsets).

**Revise.** Select an odd number of sites at random for orientation. Each unscaled X/Y read of a constant string reports its sign with probability above one half, independently conditional on the string.

**Learn.** A majority yields an orientation with a sign mistake that decays exponentially in the number of withheld sites. Measuring only outside that set allows the even-subset test to use disjoint sites.

**Test.** If five orientation reports contain two + signs and three − signs, which orientation does the majority rule report?

- A. Positive
- B. A tie
- C. Negative
- D. It uses the parity outcome instead

**Canonical sources.** [High-fidelity analysis](../science/high-fidelity.md).

### M27 A low-variance infidelity score

**Central question.** Why can the near-target count be inverse-linear in infidelity?

**Understanding target.** Connect the orientation and parity statistics to a rare fluctuation on a high-fidelity batch.

**Prerequisites.** [M10](#m10-bounded-scores-and-concentration), [M24](#m24-absolute-and-relative-precision), [M25](#m25-averaging-even-subsets), [M26](#m26-withholding-sites-to-read-the-overall-sign).

**Revise.** Multiply the complement parity by one if the orientation majority is positive and by zero otherwise. The resulting score takes values −1, 0 and 1. On the ideal string it equals one except for an orientation mistake.

**Learn.** If the true infidelity and orientation error are both small, a score deviation from one is rare. The mean still needs calibration and a bound on the contribution of mixed strings whose differing sites were all withheld. A fixed-basis variant uses random matchings and incurs an additional contamination term.

**Test.** What raises bias even with a perfectly known orientation error on the ideal string?

- A. Taking more independent shots
- B. An accepted mixed string with a constant complement
- C. Choosing a fresh random set on each shot
- D. Using the allowed even subsets

**Canonical sources.** [High-fidelity analysis](../science/high-fidelity.md).

### M28 Conjugate probabilities and shared zeros

**Central question.** Why do some stabilizer outcomes fail to isolate the all-negative fault?

**Understanding target.** Understand the algebraic restriction on one-batch stabilizer effects.

**Prerequisites.** [M03](#m03-the-equatorial-magic-state-axis), [M05](#m05-diagonal-weights-and-coherences), [M11](#m11-simulation-and-distinguishability), [M24](#m24-absolute-and-relative-precision).

**Revise.** For the two constant magic strings, a pure stabilizer effect has probabilities proportional to u + v√2 and u − v√2 for integers u and v. Conjugation exchanges the signs of the irrational part.

**Learn.** Because √2 is irrational, either probability vanishes only when both integer coefficients vanish. Refining any adaptive stabilizer measurement to pure stabilizer effects brings the same restriction to every transcript.

**Test.** If a refined stabilizer outcome has probability zero on all-positive, what is its probability on all-negative?

- A. Zero
- B. One
- C. Strictly positive but small
- D. It depends on whether the measured subset is even

**Canonical sources.** [High-fidelity analysis](../science/high-fidelity.md).

### M29 Batch size and the relative-precision transition

**Central question.** What changes when the batch grows with the fidelity requirement?

**Understanding target.** Relate the constructive logarithmic-width regime to the finite-width obstruction.

**Prerequisites.** [M24](#m24-absolute-and-relative-precision), [M26](#m26-withholding-sites-to-read-the-overall-sign), [M27](#m27-a-low-variance-infidelity-score), [M28](#m28-conjugate-probabilities-and-shared-zeros).

**Revise.** At fixed n, two mixtures that differ only in the tiny all-negative weight induce transcript distributions whose information gap is at most quadratic in that weight. A growing batch also supplies more sites for reliable orientation.

**Learn.** For fixed relative tolerance and confidence, a sufficiently large logarithmic batch supports inverse-infidelity cost. Below a sufficiently small logarithmic scale the shared-zero restriction prevents that rate. The numerical constants of the transition remain distinct.

**Test.** At fixed batch size as e tends to zero, which cost describes the stated worst-case stabilizer requirement?

- A. Constant
- B. Proportional to log(1/e)
- C. Proportional to 1/e
- D. Proportional to 1/e²

**Canonical sources.** [High-fidelity analysis](../science/high-fidelity.md).

### M30 The complete benchmark

**Central question.** Which conclusions can a verifier transfer to a device?

**Understanding target.** Combine the task definition, sharp ideal comparison, calibrated additive frontier, near-target regime and implementation costs.

**Prerequisites.** [M12](#m12-the-access-and-accuracy-contract), [M18](#m18-the-additive-estimator-end-to-end), [M21](#m21-the-single-coordinate-minimax-rate), [M22](#m22-routing-paired-measurements-on-a-line), [M23](#m23-calibration-and-readout-costs), [M29](#m29-batch-size-and-the-relative-precision-transition).

**Revise.** The ideal result compares the same global target and arbitrary repeatable batch state in two explicit access models. Disjoint CNOTs price the added quantum access. Geometry and readout errors re-enter through their own assumptions.

**Learn.** The local rate comes from an exact reduction to a classical estimation task. The ideal paired rate comes from a bounded operator score. With calibrated pair-report noise, the additive frontier follows from matching and full-record simulation. The near-target analysis uses a separate relative-precision regime. On a terminal line, a linear total report budget at fixed detector noise needs at least logarithmic depth for bounded batches. A logarithmic-depth construction also charges growing local width, decoding and gate work.

**Test.** A team has only local Pauli readouts and independently calibrated sign flips. Which project claim most directly constrains its idealized worst-case additive estimator?

- A. The paired circuit's constant-batch guarantee
- B. The logarithmic-width relative guarantee
- C. The local noisy-population-recovery rate
- D. The nearest-neighbor routing depth

**Canonical sources.** [Scientific model](../science/model.md), [Paired circuit and additive estimate](../science/circuit.md), [Single-qubit Pauli comparison](../science/local-pauli.md), [High-fidelity analysis](../science/high-fidelity.md), [Nearest-neighbor implementation](../science/connectivity.md), [Terminal line fidelity](../science/terminal-line-fidelity.md), [Noisy pair frontier](../science/noisy-pair-frontier.md), [Readout-noise model](../science/readout-noise.md), [Total report cost](../science/report-depth.md), [Verification guide](../verification/README.md).

## Can unlimited batches save detector reports?

What goes wrong if a per-batch square-root error is summed over arbitrarily many tiny batches? Count only nonempty masks and compare squared Hellinger distances.

[Starting result](../science/report-depth.md) · [Solution](../science/unlimited-batches.md) · [Finite example](../verification/check_unlimited_batches.py)
