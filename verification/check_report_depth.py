"""Exact finite tests for report counts, the mixed alternative and packet coding."""

from fractions import Fraction as F
from itertools import product
from math import ceil, exp, log, sqrt


def probability(word, width, q):
    return q ** word.bit_count() * (1 - q) ** (width - word.bit_count())


def mixture(width, masks, q):
    """Enumerate all observations without using mask intersections."""
    cross = variation = F(0)
    for y in range(1 << width):
        null = probability(y, width, q)
        other = sum(probability(y ^ x, width, q) for x in masks) / len(masks)
        cross += (other - null) ** 2 / null
        variation += abs(other - null) / 2
    return cross, variation


def check_masks():
    # When q=1/10, swapping one coordinate has second moment 73/9.
    q = F(1, 10)
    disjoint = mixture(4, [1, 2, 4, 8], q)
    assert disjoint == (F(16, 9), F(729, 1250))
    overlapping = mixture(4, [1] * 4, q)
    assert overlapping[0] == F(64, 9) and overlapping != disjoint
    a = 1 + (1 - 2 * q) ** 2 / (q * (1 - q))
    count = 0
    for layout in ((0, 1, 2, 3), (0, 0, 1, 4, 5), (1, 1, 1, 2, 4, 4)):
        n, width = 6, len(layout)
        for depth in (1, 2):
            cones = [
                sum(1 << j for j, s in enumerate(layout) if abs(i - s) <= depth)
                for i in range(n)
            ]
            assert sum(c.bit_count() for c in cones) <= (2 * depth + 1) * width
            for select in ((1 << width) - 1, 0b101010):
                original = [c & select for c in cones]
                _, full_tv = mixture(width, original, q)
                for k in range(width + 1):
                    masks = [m if c.bit_count() <= k else 0
                             for c, m in zip(cones, original)]
                    chi, tv = mixture(width, masks, q)
                    moment = sum(a ** (s & t).bit_count() - 1
                                 for s in masks for t in masks) / (n * n)
                    assert chi == moment <= (4 * depth + 1) * (a**k - 1) / n
                    assert 4 * tv**2 <= chi
                    assert full_tv <= tv + F((2 * depth + 1) * width, n * (k + 1))
                    count += 1
    return count


def check_correlated():
    # X is equally likely 00 or 11. Each defect has odd parity with fair bits.
    # Coupling by outside bits flips only the inside bit. Independent full
    # draws from the two ideal laws would change the outside with chance 1/2.
    q = F(1, 10)
    variations = []
    for ideal in (0, 3):
        assert {ideal ^ bit for bit in (1, 2)} == {1, 2}
        variations.append(mixture(2, [1, 2], q)[1])
    total = F(0)
    for y in range(4):
        laws = [sum(probability(x ^ y, 2, q) for x in pair) / 2
                for pair in ((0, 3), (1, 2))]
        total += abs(laws[0] - laws[1]) / 2
    assert total == (1 - 2 * q) ** 2 <= sum(variations) / 2

    # First query site 0, then the site named by the first report.
    # The first report has a noisy ideal bit, so conditioning matters.
    def transcript(shared_site):
        answer = {}
        for first, second in product(range(2), repeat=2):
            mass = F(0)
            for i, j in product(range(2), repeat=2):
                weight = F(i == j, 2) if shared_site else F(1, 4)
                mass += (weight * probability(first ^ (i == 0), 1, q)
                         * probability(second ^ (j == first), 1, q))
            answer[first, second] = mass
        return answer

    fresh, reused = transcript(False), transcript(True)
    assert all(x == F(1, 4) for x in fresh.values())
    assert reused[1, 1] == F(9, 100) and sum(reused.values()) == 1
    assert fresh != reused


def check_gather():
    """Follow labelled wires, with three serial CNOTs for each lane SWAP."""
    for depth in range(1, 65):
        length = 1 + (depth - 1) // 9
        packets = [[1 << (3 * i + lane) for lane in range(3)]
                   for i in range(length)]
        wanted = [row.copy() for row in packets]
        received = [packets[0]]
        layers = 1
        for _ in range(length - 1):
            # Distinct receiving registers allow all links to fire together.
            buffers = [[0] * 3 for _ in range(length)]
            for lane in range(3):
                for i in range(1, length):
                    sender, receiver = packets[i], buffers[i - 1]
                    receiver[lane] ^= sender[lane]
                    sender[lane] ^= receiver[lane]
                    receiver[lane] ^= sender[lane]
                    assert sender[lane] == 0
                layers += 3
            received.append(buffers[0])
            packets = buffers
        assert received == wanted and layers <= depth
        assert not any(any(row) for row in packets[1:])


def check_code():
    # Small systematic [6,3,3] test code. Compare all messages and all 64
    # noise patterns with actual nearest-neighbor decoding, ties broken by index.
    def encode(msg):
        word = msg
        for j, pair in enumerate(((0, 1), (1, 2), (0, 2)), 3):
            for control in pair:
                word ^= ((word >> control) & 1) << j
        return word

    code = [encode(x) for x in range(8)]
    assert len(set(code)) == 8
    assert min(w.bit_count() for w in code[1:]) == 3
    q = F(1, 10)
    for j, word in enumerate(code):
        error = F(0)
        for flips in range(64):
            y = word ^ flips
            chosen = min(range(8), key=lambda i: (y ^ code[i]).bit_count())
            if flips.bit_count() <= 1:
                assert chosen == j
            if chosen != j:
                error += probability(flips, 6, q)
        assert error <= 1 - probability(0, 6, q) - 6 * probability(1, 6, q)
    # Separate check of the sufficient, deliberately conservative lengths.
    for depth in (1, 10, 16):
        n, tolerance = 65536, 0.1
        length = 1 + (depth - 1) // 9
        k, blocks = 3 * length, ceil(n / length)
        s = ceil(max(8 * (k + 1) * log(2),
                     8 * (k * log(2) + log(8 * blocks / tolerance)) / (1 - 2 * q) ** 2))
        assert 2**k * exp(-s / 8) <= 0.5
        assert blocks * 2**k * exp(-s * (1 - 2 * q) ** 2 / 8) <= tolerance / 8
    low = (0.8 - 2 * sqrt(5 * ((73 / 9) ** 2 - 1) / 65536)) * 65536
    assert 43213 < low < 43214


if __name__ == "__main__":
    print(f"Detector mixtures: {check_masks()} truncated cases and exact overlap controls.")
    check_correlated()
    print("Correlated labels and fresh versus persistent defects passed.")
    check_gather()
    print("Packet routing: 64 depth budgets passed.")
    check_code()
    print("Block coding: 512 exact decodes, 3 sufficient lengths and report floor passed.")
