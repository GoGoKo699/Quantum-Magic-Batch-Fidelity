"""Finite checks for the noisy pair-readout result."""

from itertools import combinations, product
from math import ceil, comb, exp, log, pi, sqrt

import numpy as np
from scipy.optimize import linprog
from scipy.stats import binom


I = np.eye(2, dtype=complex)
X = np.array([[0, 1], [1, 0]], dtype=complex)
Y = np.array([[0, -1j], [1j, 0]], dtype=complex)
Z = np.diag([1, -1]).astype(complex)
SIGNS = (1, -1)
PAULIS = [np.kron(a, b) for a, b in product((I, X, Y, Z), repeat=2)][1:]
T_STATES = [np.array([1, sign * np.exp(1j * pi / 4)]) / sqrt(2) for sign in SIGNS]
INPUT_STATES = np.stack([np.kron(a, b) for a, b in product(T_STATES, repeat=2)])
MIN_SIGN_PROBABILITY = (1 - 1 / sqrt(2)) / 2
TOLERANCE = 1e-10


def expectation(observable):
    return np.einsum("ki,ij,kj->k", INPUT_STATES.conj(), observable, INPUT_STATES).real


def fine_channel(first, second_bases, p, q):
    rows = []
    for first_sign, second in zip(SIGNS, second_bases, strict=True):
        for second_sign in SIGNS:
            first_term = first_sign * (1 - 2 * p)
            second_term = second_sign * (1 - 2 * q)
            rows.append(
                (1 + first_term * expectation(first) + second_term * expectation(second)
                 + first_term * second_term * expectation(first @ second)) / 4
            )
    return np.array(rows)


def check_pair_channels():
    rate_pairs = (
        (0, 0), (0.01, 0), (0, 0.01), (0.3, 0.2),
        (0.499, 0), (0, 0.499), (0.00001, 0.001),
    )
    cases = 0
    max_residual = 0.0
    for first in PAULIS:
        commuters = [
            second for second in PAULIS
            if second is not first and np.allclose(first @ second, second @ first)
        ]
        for p, q in rate_pairs:
            floor = MIN_SIGN_PROBABILITY * max(p, q)
            h = floor / 16
            bit_channel = np.array([[1 - h, h], [h, 1 - h]])
            noisy_bits = np.kron(bit_channel, bit_channel)
            inverse = np.linalg.inv(noisy_bits)
            first_marginal = None
            for second_bases in product(commuters, repeat=2):
                channel = fine_channel(first, second_bases, p, q)
                simulated = channel @ inverse
                assert channel.min() >= floor - TOLERANCE
                assert simulated.min() >= -TOLERANCE
                assert np.allclose(simulated.sum(axis=0), 1, atol=TOLERANCE, rtol=0)
                # Deferring the second basis must leave the first report unchanged.
                marginal = simulated.reshape(2, 2, 4).sum(axis=1)
                if first_marginal is None:
                    first_marginal = marginal
                assert np.allclose(marginal, first_marginal, atol=TOLERANCE, rtol=0)
                residual = np.max(np.abs(simulated @ noisy_bits - channel))
                assert residual < TOLERANCE
                max_residual = max(max_residual, residual)
                cases += 1
    print(f"Full pair-record simulation: {cases} cases, worst residual {max_residual:.3g}.")


def check_cnot_parity_channel():
    cnot = np.eye(4)[[0, 1, 3, 2], :]
    parity = np.array([1, -1, -1, 1])
    cases = 0
    for p, q in ((0, 0), (0.03, 0), (0, 0.04), (0.1, 0.15), (0.49, 0.32)):
        followups = (cnot.T @ np.kron(Y, I) @ cnot, cnot.T @ np.kron(X, I) @ cnot)
        channel = fine_channel(cnot.T @ np.kron(I, Z) @ cnot, followups, p, q)
        beta = p / 2 + q - p * q
        expected = (1 + parity * (1 - 2 * beta)) / 2
        assert np.allclose(channel[[0, 2]].sum(axis=0), expected, atol=TOLERANCE, rtol=0)
        cases += channel.shape[1]
    print(f"Noisy CNOT parity law: {cases} product magic input and rate cases.")


def weights_after_flips(width, rate):
    return np.column_stack([
        np.convolve(
            binom.pmf(np.arange(weight + 1), weight, 1 - rate),
            binom.pmf(np.arange(width - weight + 1), width - weight, rate),
        )
        for weight in range(width + 1)
    ])


def solve_score(channel, bias_tolerance):
    size = channel.shape[0]
    target = np.zeros(size)
    target[0] = 1
    zeros = np.zeros(size)
    ones = np.ones(size)
    identity = np.eye(size)
    scores = np.concatenate((
        np.column_stack((channel.T, zeros)), np.column_stack((-channel.T, zeros)),
        np.column_stack((identity, -ones)), np.column_stack((-identity, -ones)),
    ))
    bounds = np.concatenate((target + bias_tolerance, -target + bias_tolerance, zeros, zeros))
    objective = np.append(zeros, 1)
    result = linprog(
        objective, A_ub=scores, b_ub=bounds,
        bounds=[(None, None)] * size + [(0, None)], method="highs",
        options={"primal_feasibility_tolerance": 1e-10},
    )
    assert result.success, result.message
    return result.x[:-1]


def matching_histogram(width, weight):
    """Hold out site zero for orientation and site one as padding for even widths."""
    omitted = 1 if width % 2 else 2
    pairs = tuple((site, site + 1) for site in range(omitted, width, 2))
    histogram = np.zeros(len(pairs) + 1, dtype=np.int64)
    for signs in combinations(range(width), weight):
        if 0 in signs:
            continue
        minus_sites = set(signs)
        parity_weight = sum((a in minus_sites) != (b in minus_sites) for a, b in pairs)
        histogram[parity_weight] += 1
    return histogram


def check_matching_scores():
    matching_cases = 0
    lp_cases = 0
    bias_tolerance = 0.01
    for width in range(3, 15):
        pair_count = (width - 1) // 2
        histograms = []
        for weight in range(width + 1):
            histogram = matching_histogram(width, weight)
            count = comb(width, weight)
            if weight == 0:
                assert histogram[0] == 1
            elif weight == width:
                assert histogram[0] == 0
            else:
                parity_is_compatible = width % 2 == 0 or weight % 2 == 0
                expected_count = comb(pair_count, weight // 2) if parity_is_compatible else 0
                assert histogram[0] == expected_count
                assert width * histogram[0] <= count
            histograms.append(histogram / count)
            matching_cases += 1
        largest_false_acceptance = max(histogram[0] for histogram in histograms[1:-1])
        assert abs(largest_false_acceptance - 1 / width) < TOLERANCE
        for rate in (0, 0.01, 0.09, 0.2):
            channel = weights_after_flips(pair_count, rate)
            score = solve_score(channel, bias_tolerance - 1e-8)
            mean_by_weight = channel.T @ score
            target = np.zeros_like(score)
            target[0] = 1
            assert np.max(np.abs(mean_by_weight - target)) <= bias_tolerance + TOLERANCE
            for weight, histogram in enumerate(histograms):
                mean = histogram @ mean_by_weight
                assert abs(mean - (weight == 0)) <= 1 / width + bias_tolerance + TOLERANCE
                lp_cases += 1
    print(f"Matching bias: {matching_cases} exact cases. Full score LP: {lp_cases} conditional means.")


def hard_coefficients(degree, radial_factor):
    """First coefficients of (1-z)^2 exp(-(1+z)/(1-z)) after radial smoothing."""
    exponential = np.zeros(degree + 1)
    exponential[0] = exp(-1)
    if degree:
        exponential[1] = -2 * exponential[0]
    # For the exponential factor E, the equation (1-z)^2 E' = -2E gives the recurrence.
    for j in range(2, degree + 1):
        exponential[j] = ((2 * j - 4) * exponential[j - 1] - (j - 2) * exponential[j - 2]) / j
    return np.convolve(exponential, [1, -2, 1])[:degree + 1] * radial_factor ** np.arange(degree + 1)


def check_sparse_noise_conversion():
    cases = 0
    for width in (64, 128, 256, 512):
        for rate in (2 / width, 5 / width, 0.01, 0.03):
            mu = rate * (1 - rate) / (1 - 2 * rate) ** 2
            cumulative_noise = width * mu
            if cumulative_noise < 1:
                continue
            degree = ceil(cumulative_noise)
            truncation = degree + ceil(4 * cumulative_noise)
            signed_coefficients = np.zeros(width + 1)
            signed_coefficients[:degree + 1] = hard_coefficients(
                degree, 1 - cumulative_noise ** (-1 / 3),
            )
            channel = weights_after_flips(width, rate)
            noisy_coefficients = channel @ signed_coefficients
            tail = np.sum(np.abs(noisy_coefficients[truncation + 1:]))
            tail_bound = 9 * exp(-(4 * log(2) - 1) * cumulative_noise)
            assert tail <= tail_bound + TOLERANCE
            signed_coefficients[1] -= sum(signed_coefficients)
            positive = np.maximum(signed_coefficients, 0) / 10
            negative = np.maximum(-signed_coefficients, 0) / 10
            positive[1] += 1 - sum(positive)
            negative[1] += 1 - sum(negative)
            assert positive.min() >= 0 and negative.min() >= 0
            assert abs(sum(positive) - 1) < TOLERANCE
            assert abs(sum(negative) - 1) < TOLERANCE
            assert abs(positive[0] - negative[0] - exp(-1) / 10) < TOLERANCE
            reconstructed = channel @ (positive - negative)
            assert np.sum(np.abs(reconstructed)) <= np.sum(np.abs(noisy_coefficients)) / 5 + TOLERANCE
            cases += 1
    print(f"Dimension-uniform lower construction: {cases} weight-channel tail and mass cases.")


if __name__ == "__main__":
    check_pair_channels()
    check_cnot_parity_channel()
    check_matching_scores()
    check_sparse_noise_conversion()
