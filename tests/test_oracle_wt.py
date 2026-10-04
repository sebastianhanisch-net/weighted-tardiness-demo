"""Unabhängiges Orakel für 1||ΣwⱼTⱼ: Teilmengen-DP (ohne Rüstzeit) bzw. DP über (Menge, letzter Auftrag) mit
Pareto-Front aus (Zeit, Kosten) (mit Rüstzeit) als Optimum für CP-SAT, und eine Neuberechnung der ATC-Wahl je
Schritt im Log-Raum."""

import math
import random

import numpy as np

import wt_algorithm as A


def _cost(p, d, w, fam, setup, order):
    t, c, prev = 0, 0, None
    for j in order:
        if prev is not None and fam is not None:
            t += int(setup[fam[prev]][fam[j]])
        t += p[j]
        c += w[j] * max(0, t - d[j])
        prev = j
    return c


def _optimum(p, d, w, fam=None, setup=None):
    n = len(p)
    front = {(1 << j, j): [(p[j], w[j] * max(0, p[j] - d[j]))] for j in range(n)}
    for m in range(1, 1 << n):
        for last in range(n):
            if (m, last) not in front:
                continue
            for j in range(n):
                if m >> j & 1:
                    continue
                s = int(setup[fam[last]][fam[j]]) if fam is not None else 0
                new = [(t + s + p[j], c + w[j] * max(0, t + s + p[j] - d[j])) for t, c in front[(m, last)]]
                cand = sorted(front.get((m | 1 << j, j), []) + new)
                pf, best = [], math.inf
                for t, c in cand:
                    if c < best:
                        pf.append((t, c))
                        best = c
                front[(m | 1 << j, j)] = pf
    return min(c for last in range(n) for _, c in front[((1 << n) - 1, last)])


def _atc_choices_are_argmax(p, d, w, fam, setup, order):
    rem, t, prev = set(range(len(p))), 0.0, None
    for j in order:
        pbar = sum(p[x] for x in rem) / len(rem)

        def log_score(x):
            v = math.log(w[x] / p[x]) - max(0.0, d[x] - p[x] - t) / (A.ATC_K * pbar)
            if fam is not None and prev is not None:
                v -= setup[fam[prev]][fam[x]] / (A.ATC_K_SETUP * pbar)
            return v

        if log_score(j) < max(log_score(x) for x in rem) - 1e-9:
            return False
        t += p[j] + (setup[fam[prev]][fam[j]] if fam is not None and prev is not None else 0)
        rem.remove(j)
        prev = j
    return True


def test_cp_sat_and_atc_against_independent_oracle():
    rng = random.Random(5)
    for it in range(40):
        n = rng.randint(2, 6)
        p = [rng.randint(1, 30) for _ in range(n)]
        d = [rng.randint(0, sum(p) + 3) for _ in range(n)]
        w = [rng.choice([1, 2, 4]) for _ in range(n)]
        fam = setup = None
        if it % 2:
            k = rng.randint(2, 4)
            fam = np.array([rng.randrange(k) for _ in range(n)])
            setup = np.full((k, k), rng.choice([0, 3, 10, 60]))
            np.fill_diagonal(setup, 0)
        res, proven = A.solve_exact(np.array(p), np.array(d), np.array(w), fam, setup, time_limit_seconds=20)
        assert proven
        assert res.total == _optimum(p, d, w, fam, setup)
        order = list(A.atc_order(np.array(p), np.array(d), np.array(w), fam, setup))
        assert sorted(order) == list(range(n))
        assert _atc_choices_are_argmax(p, d, w, fam, setup, order)
        assert A.evaluate_order(np.array(p), np.array(d), np.array(w), order, fam, setup).total == _cost(p, d, w, fam, setup, order)
