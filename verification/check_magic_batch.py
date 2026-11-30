"""Finite, deterministic checks for the magic-batch fidelity protocols."""

from collections import defaultdict
from functools import cache
from itertools import combinations, product
from math import comb, prod, sqrt


I = ((1, 0), (0, 1))
X = ((0, 1), (1, 0))
Y = ((0, -1j), (1j, 0))
Z = ((1, 0), (0, -1))
PAULIS = {"X": X, "Y": Y, "Z": Z}
C = tuple(tuple((x + y) / sqrt(2) for x, y in zip(rx, ry)) for rx, ry in zip(X, Y))
FLIP = (1 - 1 / sqrt(2)) / 2


def close(actual, expected):
    assert abs(actual - expected) < 1e-12, (actual, expected)


def map_matrix(left, right, operation):
    return tuple(tuple(operation(a, b) for a, b in zip(ra, rb)) for ra, rb in zip(left, right))


def kron(left, right):
    return tuple(
        tuple(a * b for a in ra for b in rb)
        for ra in left
        for rb in right
    )


def tensor(factors):
    result = ((1,),)
    for factor in factors:
        result = kron(result, factor)
    return result


def projector(operator, sign):
    return map_matrix(I, operator, lambda identity, value: (identity + sign * value) / 2)


def check_matrix(actual, expected):
    for ra, rb in zip(actual, expected, strict=True):
        for a, b in zip(ra, rb, strict=True):
            close(a, b)


def check_measurements():
    cnot = (0, 1, 3, 2)
    pair_effects = {}
    for sign in (1, -1):
        even = kron(projector(Y, sign), projector(Z, 1))
        odd = kron(projector(X, sign), projector(Z, -1))
        decoded = map_matrix(even, odd, lambda a, b: a + b)
        actual = tuple(tuple(decoded[a][b] for b in cnot) for a in cnot)
        expected = map_matrix(kron(I, I), kron(C, C), lambda a, b: (a + sign * b) / 2)
        check_matrix(actual, expected)
        pair_effects[sign] = actual

        effect = map_matrix(projector(X, sign), projector(Y, sign), lambda a, b: (a + b) / 2)
        expected = map_matrix(I, C, lambda a, b: (a + sign * b / sqrt(2)) / 2)
        check_matrix(effect, expected)

    pair_score = map_matrix(pair_effects[1], pair_effects[-1], lambda a, b: a - b)
    singleton_score = map_matrix(X, Y, lambda a, b: (a + b) / sqrt(2))
    cases = 0
    for n in range(1, 6):
        dimension = 1 << n
        total = [[0] * dimension for _ in range(dimension)]
        for mask in range(dimension):
            selected = [q for q in range(n) if mask >> q & 1]
            idle = [q for q in range(n) if not mask >> q & 1]
            # The ordering on the grouped matrix is selected wires, then idle wires.
            grouped = tensor(
                [pair_score] * (len(selected) // 2)
                + [singleton_score] * (len(selected) % 2)
                + [I] * len(idle)
            )
            permutation = []
            for index in range(dimension):
                reordered = 0
                for wire in selected + idle:
                    reordered = (reordered << 1) | (index >> (n - 1 - wire) & 1)
                permutation.append(reordered)
            expected = tensor([C if q in selected else I for q in range(n)])
            actual = [[grouped[a][b] for b in permutation] for a in permutation]
            check_matrix(actual, expected)
            for row in range(dimension):
                for col in range(dimension):
                    total[row][col] += actual[row][col] / dimension
            cases += 1
        check_matrix(total, tensor([projector(C, 1)] * n))
    return cases


def decoded_pair(sectors):
    return map_matrix(
        kron(sectors[0], projector(Z, 1)),
        kron(sectors[1], projector(Z, -1)),
        lambda a, b: a + b,
    )


def reported_pair_score(parity_flip, sign_flip, override_rate, nominal_sign_flip):
    contrast = (1 - 2 * override_rate) * (1 - 2 * nominal_sign_flip)
    sectors = []
    for bit in (0, 1):
        local = ((0, 0), (0, 0))
        for parity_error, override, sign_error in product((0, 1), repeat=3):
            probability = prod(
                rate if event else 1 - rate
                for event, rate in (
                    (parity_error, parity_flip),
                    (override, override_rate),
                    (sign_error, sign_flip),
                )
            )
            axis = (Y, X)[bit ^ parity_error ^ override]
            coefficient = probability * (-1)**(sign_error + override) / contrast
            local = map_matrix(local, axis, lambda a, b: a + coefficient * b)
        sectors.append(local)
    return decoded_pair(sectors)


def check_report_calibration():
    ideal = decoded_pair((Y, X))
    wrong = decoded_pair((X, Y))
    rates = (
        (0, 0, 0, 0),
        (0.02, 0.08, 0.02, 0.08),
        (0.49, 0.19, 0.49, 0.19),
        (0.02, 0.08, 0.07, 0.03),
        (0.13, 0.08, 0.04, 0.20),
    )
    for p, q, nominal_p, nominal_q in rates:
        scale = (1 - 2 * q) / (1 - 2 * nominal_q)
        mismatch = (p - nominal_p) / (1 - 2 * nominal_p)
        expected = map_matrix(ideal, wrong, lambda a, b: scale * (a + mismatch * (b - a)))
        check_matrix(reported_pair_score(p, q, nominal_p, nominal_q), expected)
        if (p, q) == (nominal_p, nominal_q):
            check_matrix(expected, ideal)
    for contrast in (0.61, 0.92, 1):
        for width in range(1, 13):
            terms = sum(comb(width, j) * contrast**(-j) for j in range(0, width + 1, 2))
            exact = terms / 2**(width - 1)
            closed = ((1 + 1 / contrast)**width + (1 - 1 / contrast)**width) / 2**width
            close(exact, closed)
    return len(rates) + 3 * 12


def born_probability(state, axis, sign):
    effect = projector(PAULIS[axis], sign)
    return sum(
        state[i].conjugate() * effect[i][j] * state[j]
        for i, j in product(range(2), repeat=2)
    ).real


def pauli_eigenstate(axis, sign):
    if axis == "Z":
        return (1, 0) if sign == 1 else (0, 1)
    phase = 1 if axis == "X" else 1j
    return (1 / sqrt(2), phase * sign / sqrt(2))


def quantum_transcripts(policy, hidden):
    """Branch on projective Born probabilities for a fixed C-basis input."""
    result = {}
    states = tuple((1 / sqrt(2), (1 - 2 * bit) * (1 + 1j) / 2) for bit in hidden)

    def visit(history, current, weight):
        action = policy(history)
        if action is None:
            result[history] = weight
            return
        wire, axis = action
        for sign in (1, -1):
            born = born_probability(current[wire], axis, sign)
            updated = current[:wire] + (pauli_eigenstate(axis, sign),) + current[wire + 1:]
            visit(history + (sign,), updated, weight * born)

    visit((), states, 1)
    return result


def classical_transcripts(policy, hidden):
    """Sample the whole noisy word before running the adaptive policy."""
    result = defaultdict(float)

    def visit(history, previous, noisy, weight):
        action = policy(history)
        if action is None:
            result[history] += weight
            return
        wire, axis = action
        last = previous[wire]
        if last is None and axis in ("X", "Y"):
            choices = ((1 - 2 * noisy[wire], 1),)
        elif last is not None and last[0] == axis:
            choices = ((last[1], 1),)
        else:
            choices = ((1, 0.5), (-1, 0.5))
        for sign, probability in choices:
            updated = previous[:wire] + ((axis, sign),) + previous[wire + 1:]
            visit(history + (sign,), updated, noisy, weight * probability)

    for noisy in product((0, 1), repeat=len(hidden)):
        weight = prod(1 - FLIP if a == b else FLIP for a, b in zip(hidden, noisy))
        visit((), (None,) * len(hidden), noisy, weight)
    return result


def policy_first_z(history):
    choices = [
        (2, "Z"),
        (0, "Y") if history[:1] == (1,) else (1, "X"),
        (2, "X"),
        (2, "X"),
        (1, "Y") if history[:1] == (1,) else (0, "X"),
    ]
    return choices[len(history)] if len(history) < len(choices) else None


def policy_branch_and_stop(history):
    choices = [
        (1, "X"),
        (0, "X") if history[:1] == (1,) else (2, "Y"),
        (1, "Y"),
        (0, "Z"),
    ]
    if len(history) == 2 and history[0] != history[1]:
        return None
    return choices[len(history)] if len(history) < len(choices) else None


def check_adaptive_reduction():
    cases = 0
    for policy in (policy_first_z, policy_branch_and_stop):
        for hidden in product((0, 1), repeat=3):
            quantum = quantum_transcripts(policy, hidden)
            classical = classical_transcripts(policy, hidden)
            close(sum(quantum.values()), 1)
            close(sum(classical.values()), 1)
            for transcript in quantum.keys() | classical.keys():
                close(quantum.get(transcript, 0), classical.get(transcript, 0))
            cases += 1
    return cases


@cache
def majority_plus(size, negatives):
    probabilities = [1.0]
    for position in range(size):
        positive = FLIP if position < negatives else 1 - FLIP
        updated = [0.0] * (len(probabilities) + 1)
        for count, p in enumerate(probabilities):
            updated[count] += (1 - positive) * p
            updated[count + 1] += positive * p
        probabilities = updated
    return sum(probabilities[size // 2 + 1:])


@cache
def even_parity_mean(bits):
    signs = [
        (-1) ** sum(bit * keep for bit, keep in zip(bits, picked))
        for picked in product((0, 1), repeat=len(bits))
        if sum(picked) % 2 == 0
    ]
    return sum(signs) / len(signs)


def check_high_fidelity():
    cases = 0
    for size in range(2, 11):
        for negatives in range(size + 1):
            hidden = (1,) * negatives + (0,) * (size - negatives)
            mixed = 0 < negatives < size
            close(1 - even_parity_mean(hidden), int(mixed))
            for k in range(1, size, 2):
                alpha = majority_plus(k, k)
                expected_score = 0
                expected_squared_loss = 0
                for held in combinations(range(size), k):
                    rest = tuple(bit for i, bit in enumerate(hidden) if i not in held)
                    acceptance = majority_plus(k, sum(hidden[i] for i in held))
                    parity = even_parity_mean(rest)
                    close(parity, int(len(set(rest)) == 1))
                    expected_score += acceptance * parity
                    expected_squared_loss += 1 + acceptance - 2 * acceptance * parity
                expected_score /= comb(size, k)
                expected_squared_loss /= comb(size, k)
                if mixed:
                    assert 0 <= expected_score <= 2 * k / size + 1e-12
                else:
                    close(expected_score, alpha if negatives else 1 - alpha)
                assert expected_squared_loss <= 2 * (1 - expected_score) + 1e-12
                cases += 1
    return cases


def perfect_matchings(wires):
    if not wires:
        yield ()
        return
    for index, partner in enumerate(wires[1:], 1):
        remaining = wires[1:index] + wires[index + 1:]
        for matching in perfect_matchings(remaining):
            yield ((wires[0], partner),) + matching


def matching_count(width):
    return prod(range(1, width, 2))


def check_fixed_basis_matching():
    # Only half of the projective negative signs are kept by the fair basis coin.
    decoded_minus = decoded_pair((projector(Y, -1), projector(X, -1)))
    identity = kron(I, I)
    score = map_matrix(identity, decoded_minus, lambda a, b: a - b)
    ideal_parity = decoded_pair((Y, X))
    check_matrix(score, map_matrix(identity, ideal_parity, lambda a, b: (a + b) / 2))

    cases = 0
    for width in range(2, 11, 2):
        matchings = list(perfect_matchings(tuple(range(width))))
        assert len(matchings) == matching_count(width)
        for negatives in range(width + 1):
            compatible = sum(
                all((i < negatives) == (j < negatives) for i, j in matching)
                for matching in matchings
            )
            if negatives % 2:
                assert compatible == 0
            else:
                assert compatible == matching_count(negatives) * matching_count(width - negatives)
            if 0 < negatives < width:
                assert compatible * (width - 1) <= len(matchings)
            cases += 1
    return cases


def route_pair(left, right):
    swaps = [("swap", i, i + 1) for i in range(left, right - 1)]
    return swaps + [("cnot", right - 1, right)]


def run_permutation(word, operations):
    for gate, first, second in operations:
        first_bit = word >> first & 1
        second_bit = word >> second & 1
        if gate == "swap":
            word ^= (first_bit ^ second_bit) * ((1 << first) | (1 << second))
        else:
            word ^= first_bit << second
    return word


def check_routes():
    masks = 0
    permutations = 0
    for size in range(1, 9):
        max_distances = []
        for mask in range(1 << size):
            selected = [wire for wire in range(size) if mask >> wire & 1]
            pairs = list(zip(selected[::2], selected[1::2]))
            paths = [route_pair(a, b) for a, b in pairs]
            assert all(b < c for (_, b), (c, _) in zip(pairs, pairs[1:]))
            assert all(abs(i - j) == 1 for path in paths for _, i, j in path)
            for (a, b), path in zip(pairs, paths, strict=True):
                assert len(path) == b - a
            costs = [3 * (len(path) - 1) + 1 for path in paths]
            assert sum(costs) <= 3 * (size - 1)
            max_distances.append(max((b - a for a, b in pairs), default=0))

            # Gates act by basis permutations with no phases. Equality on every
            # word therefore checks the full unitary, including coherent states.
            flat = [gate for path in paths for gate in path]
            # Inverse swaps here only translate wire labels for the comparison.
            reorder = [gate for gate in reversed(flat) if gate[0] == "swap"]
            ideal = [("cnot", a, b) for a, b in pairs]
            for word in range(1 << size):
                physical = run_permutation(word, flat)
                assert run_permutation(physical, reorder) == run_permutation(word, ideal)
                permutations += 1
            masks += 1
        for cutoff in range(size):
            longer = sum(distance > cutoff for distance in max_distances)
            assert longer * 2**cutoff <= size * 2**size
    return masks, permutations


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O to enable assertion checks.")
    print(f"Paired measurement and additive projector: {check_measurements()} subset cases passed.")
    print(f"Adaptive local-Pauli transcripts: {check_adaptive_reduction()} policy and input cases passed.")
    print(f"High-fidelity score: {check_high_fidelity()} sign-weight and withheld-size cases passed.")
    print(f"Fixed-basis matching: {check_fixed_basis_matching()} width and sign-weight cases passed.")
    print(f"Calibrated report noise: {check_report_calibration()} observable and moment cases passed.")
    mask_count, route_count = check_routes()
    print(f"Line routing: {mask_count} subsets and {route_count} basis-state actions passed.")
