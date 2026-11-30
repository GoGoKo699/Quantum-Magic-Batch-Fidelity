"""Finite checks for terminal Bell-path readout and its fidelity score."""

from itertools import product


# Pauli convention i**phase X**x Z**z.
IDENTITY = (0, 0, 0)


def multiply(a, b):
    p, x, z = a
    q, u, v = b
    return (p + q + 2 * (z & u).bit_count()) % 4, x ^ u, z ^ v


def pauli(axis, qubit):
    bit = 1 << qubit
    return {"X": (0, bit, 0), "Y": (1, bit, bit), "Z": (0, 0, bit)}[axis]


def pullback(operator, circuit, data_mask):
    p, x, z = operator
    for gate, first, second in reversed(circuit):
        if gate == "H":
            if (x & first) and (z & first):
                p ^= 2
            if bool(x & first) != bool(z & first):
                x ^= first
                z ^= first
        else:
            if x & first:
                x ^= second
            if z & second:
                z ^= first
    if x & ~data_mask:
        return None
    return p, x & data_mask, z & data_mask


def product_of(operators):
    result = IDENTITY
    for op in operators:
        result = multiply(result, op)
    return result


def circuit_and_measurements(n, selected, branch):
    gates = []
    physical = []
    logical = []
    selected_set = set(selected)
    omitted = [i for i in range(n) if i not in selected_set]

    def h(qubit):
        gates.append(("H", 1 << qubit, 0))

    def cx(control, target):
        gates.append(("CX", 1 << control, 1 << target))

    if selected:
        start, end = selected[0], selected[-1]
        # Port labels of each edge point from left to right along the path.
        edges = {i: (n + 2 * i, n + 2 * i + 1) for i in range(start, end)}
        for left, right in edges.values():
            h(left)
            cx(left, right)

        for site in range(start, end + 1):
            if site in selected_set:
                if site > start:
                    cx(site, edges[site - 1][1])
                if site < end:
                    cx(site, edges[site][0])
            else:
                # The two Z reads at these outputs represent XX and ZZ.
                left, right = edges[site - 1][1], edges[site][0]
                cx(left, right)
                h(left)

        for first, last in zip(selected, selected[1:]):
            ports = [edges[first][0], edges[last - 1][1]]
            ports += [edges[site][0] for site in range(first + 1, last)]
            physical.append(product_of(pauli("Z", port) for port in ports))
            logical.append(multiply(pauli("Z", first), pauli("Z", last)))

        axes = ["Y" if branch and site == start else "X" for site in selected]
        global_sign = product_of(pauli(axis, site) for axis, site in zip(axes, selected))
        physical.append(multiply(global_sign, product_of(
            pauli("Z", edges[site - 1][1]) for site in omitted if start < site < end
        )))
        logical.append(global_sign)

    for site in omitted:
        physical.append(pauli("Z", site))
        logical.append(pauli("Z", site))
    return gates, physical, logical


def check_circuit():
    circuits = 0
    characters = 0
    for n in range(1, 8):
        data_mask = (1 << n) - 1
        for selection in range(1 << n):
            selected = [i for i in range(n) if (selection >> i) & 1]
            for branch in range(2) if selected else range(1):
                gates, physical, logical = circuit_and_measurements(n, selected, branch)
                assert len(physical) == len(logical) == n
                circuits += 1
                for mask in range(1 << n):
                    observed = product_of(p for i, p in enumerate(physical) if (mask >> i) & 1)
                    expected = product_of(p for i, p in enumerate(logical) if (mask >> i) & 1)
                    assert pullback(observed, gates, data_mask) == expected, (n, selected, branch, mask)
                    characters += 1
    return circuits, characters


def score_numerator(relative_signs, global_sign, branch):
    """Return the terminal score times 2**(selected_count/2), exactly."""
    if not relative_signs:
        return 1
    # These values are scaled by sqrt(2) for odd multiples of pi/4.
    cosines = (1, 1, 0, -1, -1, -1, 0, 1)
    sines = (0, 1, 1, 1, 0, -1, -1, -1)
    angle = sum(relative_signs) % 8
    scale = 1 << (len(relative_signs) // 2)
    phase_values = (cosines, sines)[branch]
    return 2 * global_sign * scale * phase_values[angle]


def check_scores():
    even_terms = (1, 0, -1, 0)
    odd_terms = (0, 1, 0, -1)
    sectors = 0
    assert score_numerator((), global_sign=1, branch=0) == 1
    for m in range(1, 11):
        for signs in product((1, -1), repeat=m - 1):
            full_signs = (1,) + signs
            negative_mask = sum(1 << j for j, z in enumerate(full_signs) if z < 0)
            real = imag = 0
            for word in range(1 << m):
                sign = (-1) ** ((word & negative_mask).bit_count() % 2)
                terms = word.bit_count() % 4
                real += sign * even_terms[terms]
                imag += sign * odd_terms[terms]
            for global_sign in (1, -1):
                for branch, expansion_coefficient in enumerate((real, imag)):
                    observed = score_numerator(full_signs, global_sign, branch)
                    expected = 2 * global_sign * expansion_coefficient
                    assert observed == expected, (m, signs, global_sign, branch)
                    assert observed ** 2 <= 4 * (1 << m)
                sectors += 1
    return sectors


if __name__ == "__main__":
    circuits, characters = check_circuit()
    sectors = check_scores()
    print(f"PASS: {circuits} line circuits and {characters} joint Pauli characters (n=1..7)")
    print(f"PASS: {sectors} nonempty trigonometric score sectors (m=1..10) plus the empty subset")
