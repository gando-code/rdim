"""Exact finite controls for Rdim's Zayin threat and recovery specifications."""

import json
from fractions import Fraction


def compact_clock_packet():
    """Use clean clock channels to constrain the third channel."""
    sensitivities = (0, 1, 2)
    clean = (1, 3, 5)
    injected = (1, 3, 9)

    def fit_first_two(trace):
        slope = Fraction(trace[1] - trace[0], sensitivities[1] - sensitivities[0])
        fitted = tuple(trace[0] + slope * k for k in sensitivities)
        return slope, fitted

    scalar, prediction = fit_first_two(injected)
    return clean == fit_first_two(clean)[1], prediction != injected, prediction == clean, {
        "scalar": str(scalar), "fault_residual": str(injected[2] - prediction[2])
    }


def passive_boundary_echo():
    incident = 4
    clean_return = 1
    injected_return = 5
    clean_r = Fraction(clean_return, incident)
    invalid_r = Fraction(injected_return, incident)
    energy_remaining = incident**2 - clean_return**2
    return abs(clean_r) <= 1, abs(invalid_r) > 1, energy_remaining >= 0, {
        "reference_reflection": str(clean_r), "invalid_reflection": str(invalid_r),
        "reference_unreflected_energy": energy_remaining,
    }


def restoring_stiffness():
    wave_number_squared = 1
    reference_stiffness, fault_stiffness = 1, -2
    reference_spectrum = wave_number_squared + reference_stiffness
    fault_spectrum = wave_number_squared + fault_stiffness
    return reference_spectrum > 0, fault_spectrum < 0, reference_spectrum == 2, {
        "reference_mode_squared": reference_spectrum, "fault_mode_squared": fault_spectrum
    }


def finite_mellin_window():
    direct = Fraction(2, 3)
    moment = Fraction(1, 3)
    surface = Fraction(1)
    uncorrected = -moment
    corrected = surface - moment
    return corrected == direct, uncorrected != direct, corrected == direct, {
        "boundary_term": str(surface), "omitted_term_residual": str(direct - uncorrected)
    }


def pole_residue():
    sample_radius = Fraction(1, 20)

    def extract_residue(residue):
        def function(z):
            return residue / z + 3

        return sample_radius * (function(sample_radius) - function(-sample_radius)) / 2

    reference = extract_residue(2)
    wrong_orientation = extract_residue(-2)
    corrected = -wrong_orientation
    return reference == 2, wrong_orientation != reference, corrected == reference, {
        "reference_residue": str(reference), "fault_residue": str(wrong_orientation)
    }


def nested_facets():
    clean = ((Fraction(1, 4), Fraction(1, 4)), (Fraction(3, 4), Fraction(1, 4)),
             (Fraction(1, 4), Fraction(3, 4)))
    injected = clean[:1] + ((Fraction(5, 4), Fraction(1, 4)),) + clean[2:]

    def inside_square(vertices):
        return all(0 <= coord <= 1 for vertex in vertices for coord in vertex)

    excess = max(vertex[0] - 1 for vertex in injected)
    rebuilt = injected[:1] + (clean[1],) + injected[2:]
    return inside_square(clean), not inside_square(injected), inside_square(rebuilt), {
        "facet_violation": str(excess), "restoration_source": "independent reference vertex"
    }


def complete_ensemble():
    expected_count = 10
    accepted = ((1, 10),)
    all_outcomes = accepted + ((9, -2),)

    def aggregate(groups):
        count = sum(n for n, _ in groups)
        if count != expected_count:
            return None
        return Fraction(sum(n * impulse for n, impulse in groups), count)

    reference = aggregate(all_outcomes)
    incomplete = aggregate(accepted)
    return reference == Fraction(-4, 5), incomplete is None, reference < 0, {
        "conditional_impulse": 10, "inclusive_impulse": str(reference), "incomplete": "unknown"
    }


def octonion_product(left, right):
    oriented_cycles = ((1, 2, 3), (1, 4, 5), (1, 7, 6), (2, 4, 6),
                       (2, 5, 7), (3, 4, 7), (3, 6, 5))
    products = {}
    for i, j, k in oriented_cycles:
        for first, second, result in ((i, j, k), (j, k, i), (k, i, j)):
            products[first, second] = (1, result)
            products[second, first] = (-1, result)

    (left_sign, a), (right_sign, b) = left, right
    factor = left_sign * right_sign
    if a == 0 or b == 0:
        return factor, a or b
    if a == b:
        return -factor, 0
    sign, index = products[a, b]
    return factor * sign, index



def octonion_brackets():
    def compare(i, j, k):
        a, b, c = (1, i), (1, j), (1, k)
        return (octonion_product(octonion_product(a, b), c),
                octonion_product(a, octonion_product(b, c)))

    associative = compare(1, 2, 3)
    left, right = compare(1, 2, 4)
    return associative == ((-1, 0), (-1, 0)), left != right, left == (1, 7), {
        "left_bracket_sign_basis": left, "right_bracket_sign_basis": right
    }


def is_causal_edge(start, end):
    t0, x0 = start
    t1, x1 = end
    return t1 >= t0 and (t1 - t0)**2 >= (x1 - x0)**2


def causal_overlap():
    coordinate = {"A": (0, 0), "B": (1, 1), "C": (2, 0), "D": (1, 2)}
    clean = (("A", "B"), ("B", "C"))
    bad = ("A", "D")

    def rejected(edges):
        return [(start, end) for start, end in edges
                if not is_causal_edge(coordinate[start], coordinate[end])]

    mutated = clean + (bad,)
    faults = rejected(mutated)
    repaired = tuple(edge for edge in mutated if edge not in faults)
    return not rejected(clean), faults == [bad], repaired == clean, {
        "rejected_edges": faults, "recovered_edges": repaired
    }


def total_variation(a, b):
    return sum(abs(x - y) for x, y in zip(a, b, strict=True)) / 2


def inaccessible_histories():
    visible_a = (Fraction(1, 2), Fraction(1, 2))
    visible_b = (Fraction(1, 2), Fraction(1, 2))
    witness_a = (Fraction(1), Fraction(0))
    witness_b = (Fraction(0), Fraction(1))

    without_witness = total_variation(visible_a, visible_b)
    with_witness = total_variation(witness_a, witness_b)
    return with_witness == 1, without_witness == 0, with_witness == 1, {
        "blocked_total_variation": str(without_witness),
        "blocked_equal_prior_accuracy_ceiling": str((1 + without_witness) / 2),
        "surviving_witness_total_variation": str(with_witness),
    }


def run():
    fixtures = (compact_clock_packet, passive_boundary_echo, restoring_stiffness,
                finite_mellin_window, pole_residue, nested_facets, complete_ensemble,
                octonion_brackets, causal_overlap, inaccessible_histories)
    cases = {}
    for index, fixture in enumerate(fixtures, start=1):
        baseline, mutation, recovery, details = fixture()
        cases[f"Z{index:02}"] = {
            "fixture": fixture.__name__, "baseline_verified": baseline,
            "mutation_detected": mutation, "stipulated_recovery_or_abstention": recovery,
            "details": details,
        }
    return {"scope": "exact synthetic fixtures only", "cosmic_event_likelihood": None, "cases": cases}


if __name__ == "__main__":
    report = run()
    print(json.dumps(report, indent=2, sort_keys=True))
    if not all(case["baseline_verified"] and case["mutation_detected"] and
               case["stipulated_recovery_or_abstention"] for case in report["cases"].values()):
        raise SystemExit(1)
