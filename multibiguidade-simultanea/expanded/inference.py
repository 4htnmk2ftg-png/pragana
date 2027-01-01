"""Two-sided, post hoc sensitivity tests of the paired net-score contrast.

Run with Python 3.10+ and NumPy. Both null distributions use integer counts.
See README.md for assumptions and the scope of interpretation.
"""
from collections import Counter, defaultdict
import csv
from fractions import Fraction
from math import comb, prod
from pathlib import Path
from random import Random
import json
from analyze import rcols, sets

ROOT = Path(__file__).resolve().parent
# Numeric case ranges encode generation batches, not dialogue groups.
BATCHES = [(1, 258, 129), (259, 591, 167), (592, 1016, 212)]


def check_inputs(rows):
    by_id = {x['caso']: x for x in rows}
    for lo, hi, count in BATCHES:
        ids = list(range(lo, hi + 1))
        Random(719771 + lo - 1).shuffle(ids)
        assigned = set(ids[:count])
        for case in ids:
            assert by_id[case]['simultanea_por'] == ('X' if case in assigned else 'Y')
    # A vote from each of three match judges per summary. Separately, a
    # binary flag from each audit judge, with no identifying commentary.
    votes = defaultdict(dict)
    with open(ROOT/'votos.csv', encoding='utf-8') as f:
        for r in csv.DictReader(f):
            key = (int(r['caso']), r['instrucao'])
            j = int(r['avaliador'])
            assert j not in votes[key] and 1 <= j <= 3
            votes[key][j] = r
    assert len(votes) == 2 * len(rows)
    for i, x in by_id.items():
        for side in 'DS':
            ticket = list(votes[i, side].values())
            assert len(ticket) == 3
            for u in range(1, 6):
                v = [int(t[f'unidade_{u}']) for t in ticket]
                expected = x[f'votos_{side}{u}']
                if u <= x['unidades']:
                    assert set(v) <= {0, 1} and sum(v) == expected
                else:
                    assert v == [-1, -1, -1] and expected == -1
            flags = [int(t['algum_alerta_na_auditoria_separada']) for t in ticket]
            assert set(flags) <= {0, 1} and sum(flags) == x['alertas_' + side]
            assert x['erros_' + side] == 0 or sum(flags) >= 2


def delta(r):
    return r['acertos_S'] - r['erros_S'] - r['acertos_D'] + r['erros_D']


def convolve(first, second):
    out = Counter()
    for i, ni in first.items():
        for j, nj in second.items():
            out[i + j] += ni * nj
    return out


def tail(dist, obs):
    return float(Fraction(sum(n for d, n in dist.items() if abs(d) >= abs(obs)),
                          sum(dist.values())))


def writer_null(rows):
    """Condition on the number of retained assignments of S to X in one batch.

    Under the sharp null, each writer's item score is fixed. Giving S to X
    contributes X-Y, giving S to Y contributes Y-X. First count assignments
    among non-ties, then fill the remaining slots from zero contrasts.
    """
    size = len(rows)
    assigned = sum(x['simultanea_por'] == 'X' for x in rows)
    contrasts = [delta(x) * (1 if x['simultanea_por'] == 'X' else -1) for x in rows]
    zeros = contrasts.count(0)
    dist = Counter({(0, 0): 1})
    for w in filter(None, contrasts):
        after = Counter()
        for (num_x, score), count in dist.items():
            after[num_x + 1, score + w] += count
            after[num_x, score - w] += count
        dist = after
    totals = Counter()
    for (used, score), count in dist.items():
        remaining = assigned - used
        if 0 <= remaining <= zeros:
            totals[score] += count * comb(zeros, remaining)
    assert sum(totals.values()) == comb(size, assigned)
    return totals, dict(pairs=size, X_writes_S=assigned, ties=zeros,
                        observed=sum(map(delta, rows)))


def test(rows):
    obs = sum(map(delta, rows))
    fisher = Counter({0: 1})
    batches = []
    for lo, hi, _ in BATCHES:
        sub = [x for x in rows if lo <= x['caso'] <= hi]
        dist, summary = writer_null(sub)
        fisher = convolve(fisher, dist)
        batches.append(summary)
    assert sum(fisher.values()) == prod(comb(a['pairs'], a['X_writes_S']) for a in batches)
    # This second test uses a different null: independent, equiprobable
    # signs of nonzero block totals, conditional on their magnitudes.
    net = Counter()
    for x in rows:
        net[x['bloco']] += delta(x)
    sign = Counter({0: 1})
    for value in filter(None, net.values()):
        sign = convolve(sign, {value: 1, -value: 1})
    assert sum(sign.values()) == 2**sum(v != 0 for v in net.values())
    return dict(pairs=len(rows), blocks=len(net), nonzero_blocks=sum(v != 0 for v in net.values()),
                difference=obs, mean=obs/len(rows), batch_counts=batches,
                writer_assignment_p=tail(fisher, obs), block_sign_flip_p=tail(sign, obs))


if __name__ == '__main__':
    data = rcols()
    check_inputs(data)
    groups = sets(data)
    result = {g: test(groups[g]) for g in ('total', 'novos', 'originais', 'sem_base', 'unico', 'todos')}
    for group, v in result.items():
        print(group, v['pairs'], v['difference'], v['writer_assignment_p'], v['block_sign_flip_p'])
    (ROOT/'inference.json').write_text(json.dumps(result, indent=2)+'\n', encoding='utf-8')
