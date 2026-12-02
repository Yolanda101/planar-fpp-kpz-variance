"""Exact finite-graph checks for exponential first-passage percolation.

Compare forward hitting-time moments with boundary collisions obtained by
growing fresh clusters backwards from the target. Standard library only.
"""
from functools import cache
from fractions import Fraction as F


def grid_edges(width, height):
    edges = []
    for y in range(height):
        for x in range(width):
            v = x + width * y
            if x + 1 < width:
                edges.append((v, v + 1))
            if y + 1 < height:
                edges.append((v, v + width))
    return edges


def boundary_edges(edges):
    def boundary(cluster):
        for index, (u, v) in enumerate(edges):
            has_u = u in cluster
            has_v = v in cluster
            if has_u != has_v:
                yield index, (v if has_u else u)

    return boundary


def reverse_exit(edges, boundary, target, forbidden):
    @cache
    def distribution(reverse):
        cut = list(boundary(reverse))
        counts = [F(0)] * len(edges)
        for index, vertex in cut:
            if vertex in forbidden:
                counts[index] += 1
            else:
                for i, mass in enumerate(distribution(reverse | {vertex})):
                    counts[i] += mass
        return tuple(x / len(cut) for x in counts)
    result = distribution(frozenset({target}))
    distribution.cache_clear()
    return result

def check_graph(edges, source, target):
    boundary = boundary_edges(edges)

    @cache
    def moments(cluster):
        if target in cluster:
            return F(0), F(0)
        cut = list(boundary(cluster))
        step = F(1, len(cut))
        successors = [moments(cluster | {v}) for _, v in cut]
        future_mean = step * sum(h for h, _ in successors)
        mean = step + future_mean
        second = 2 * step * mean + step * sum(s for _, s in successors)
        return mean, second

    @cache
    def energies(cluster):
        if target in cluster:
            return F(0), F(0), F(0)
        cut = list(boundary(cluster))
        step = F(1, len(cut))
        exit_prob = reverse_exit(edges, boundary, target, cluster)
        mean = moments(cluster)[0]
        assert sum(exit_prob) == 1
        for index, v in cut:
            assert exit_prob[index] == mean - moments(cluster | {v})[0]
        collision = sum(x*x for x in exit_prob)
        dispersion = sum((exit_prob[i] - step)**2 for i, _ in cut)
        totals = [step * collision, step**2, step * dispersion]
        for _, v in cut:
            for j, value in enumerate(energies(cluster | {v})):
                totals[j] += step * value
        return tuple(totals)

    start = frozenset({source})
    h, second = moments(start)
    var = second - h*h
    collision, clock, order = energies(start)
    assert collision == var == clock + order
    return h, var, clock, order


def check_covariance(edges, source, v, w):
    boundary = boundary_edges(edges)

    @cache
    def calculate(cluster):
        # Remaining times to v and w, their product moment, and integrated overlap.
        if v in cluster and w in cluster:
            return (F(0),) * 4
        cut = list(boundary(cluster))
        step = F(1, len(cut))
        successors = [calculate(cluster | {u}) for _, u in cut]
        mean_v = F(0) if v in cluster else step * (1 + sum(row[0] for row in successors))
        mean_w = F(0) if w in cluster else step * (1 + sum(row[1] for row in successors))
        if v in cluster or w in cluster:
            return mean_v, mean_w, F(0), F(0)
        product = step * (mean_v + mean_w + sum(row[2] for row in successors))
        p_v = reverse_exit(edges, boundary, v, cluster)
        p_w = reverse_exit(edges, boundary, w, cluster)
        local_overlap = sum(a*b for a, b in zip(p_v, p_w))
        integral = step * (local_overlap + sum(row[3] for row in successors))
        return mean_v, mean_w, product, integral

    h_v, h_w, product, overlap = calculate(frozenset({source}))
    assert product - h_v*h_w == overlap
    return overlap


if __name__ == "__main__":
    cases = [(2, 1, 1), (2, 2, 1), (3, 2, 2), (3, 3, 2), (3, 3, 8), (4, 3, 3)]
    for width, height, z in cases:
        result = check_graph(grid_edges(width, height), 0, z)
        if (width, height, z) == (2, 2, 1):
            assert result == (F(7, 8), F(39, 64), F(7, 16), F(11, 64))
        print(f"{width} x {height}, source 0, target {z}")
        print("  mean, variance, clock, growth order =", ", ".join(map(str, result)))
    for width, height, v, w in [(2, 2, 1, 2), (3, 3, 2, 5), (3, 3, 2, 8)]:
        cov = check_covariance(grid_edges(width, height), 0, v, w)
        print(f"{width} x {height}, targets {v} and {w}: covariance = {cov}")
    print("All exact identities verified.")
