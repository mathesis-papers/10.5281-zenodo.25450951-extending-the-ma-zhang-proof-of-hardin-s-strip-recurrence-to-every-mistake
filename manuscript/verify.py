"""Exact calculations for the two directions of Hardin's table."""
from collections import Counter
from itertools import product
from sympy import Matrix, Poly, symbols

x = symbols("x")


def orbit(word):
    def first(w):
        order = {}
        return tuple(order.setdefault(c, len(order)) for c in w)
    return min(first(word), first(word[::-1]))


def matrices(direction, t):
    words = list(product(range(3), repeat=t))
    ids = {w: i for i, w in enumerate(sorted(set(map(orbit, words))))}
    labels = [ids[orbit(w)] for w in words]
    def horizontal(s):
        return sum(a == b for a, b in zip(s, s[1:])) if direction == 'C' else 0
    costs = [horizontal(s) for s in words]
    init = [[0]*len(ids) for _ in range(3)]
    for i, c in zip(labels, costs):
        if c <= 2:
            init[c][i] += 1
    arcs = []
    for r, i in ids.items():
        if horizontal(r) > 2:
            continue
        options = Counter()
        for s, j, h in zip(words, labels, costs):
            if h > 2:
                continue
            c = h + sum((a == b) + (d == e)
                        for a, b, d, e in zip(r, s[1:], r[1:], s))
            if direction == 'R':
                c += sum(a == b for a, b in zip(r, s))
            if c <= 2:
                options[j, c] += 1
        arcs.extend((i, j, c, m) for (j, c), m in options.items())
    proper = [i for i, a in enumerate(init[0]) if a]
    index = {i: j for j, i in enumerate(proper)}
    b = Matrix.zeros(len(index))
    for i, j, c, m in arcs:
        if i in index and not c:
            b[index[i], index[j]] = m
    return b, init, arcs


def series(direction, t, nmax=0):
    b, v, arcs = matrices(direction, t)
    l = b.rows
    p = Poly.from_list(b.charpoly().all_coeffs()[::-1], x)
    limit = 3*(l+1)
    counts = [[0] for _ in range(3)]
    for n in range(1, max(limit, nmax)+1):
        for d in range(3):
            counts[d].append(sum(v[d]))
        w = [[0]*len(v[0]) for _ in range(3)]
        for i, j, c, m in arcs:
            for d in range(c, 3):
                w[d][j] += m*v[d-c][i]
        v = w
    print(direction, t, 'types', l, 'det degree', p.degree())
    print('D ascending', p.all_coeffs()[::-1])
    for d, a in enumerate(counts):
        # Compute the labelled numerator first, before the constant correction.
        q = p**(d+1)
        bound = (l+1)*(d+1)
        label = (Poly.from_list(a[::-1], x)*q).rem(Poly(x**(bound+1), x))
        if d == 1:
            print('gcd of D and labelled N1', label.gcd(p).as_expr())
            assert label.gcd(p).degree() == 0
        # The three constant colorings have orbit size three.
        for n in range(1, len(a)):
            width, height = (t, n) if direction == 'C' else (n, t)
            edges = (width-1)*(3*height-2)
            a[n], r = divmod(a[n]+3*(edges == d), 6)
            assert r == 0
        num = (Poly.from_list(a[::-1], x)*q).rem(Poly(x**(bound+1), x))
        g = q.gcd(num)
        u, v = num.exquo(g), q.exquo(g)
        if v.nth(0) == -1:
            u, v = -u, -v
        assert v == q
        print(' d', d, 'order', v.degree(), 'last', u.degree(), u.LC())
        if d == 2:
            print(' numerator ascending', u.all_coeffs()[::-1])
            if direction == 'C' and t == 6:
                print('P', p.all_coeffs()[::-1], 'squarefree', p.is_sqf)
                print('lags', [-c for c in v.all_coeffs()[::-1][1:]])
                print('tail', [u.nth(i) for i in range(28, 34)])
    return counts


if __name__ == '__main__':
    for direction, end in [('C', 7), ('R', 6)]:
        for t in range(2 if direction == 'C' else 1, end+1):
            series(direction, t)
