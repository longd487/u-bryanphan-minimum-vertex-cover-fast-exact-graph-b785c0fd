import os
import sys
sys.setrecursionlimit(10000)


def mis_size(adj, verts):
    # Maximum independent set size on induced subgraph `verts` (bitmask),
    # adj[v] = neighbour bitmask. Branch and bound with degree<=1 forcing.
    best = 0
    # greedy lower bound: fewest-neighbours-first
    cand = verts
    greedy = 0
    while cand:
        # pick min-degree vertex in cand
        m = cand
        bv = -1
        bd = 99
        while m:
            lsb = m & -m
            v = lsb.bit_length() - 1
            d = (adj[v] & cand).bit_count()
            if d < bd:
                bd = d
                bv = v
                if d <= 1:
                    break
            m ^= lsb
        greedy += 1
        cand &= ~(adj[bv] | (1 << bv))
    best = greedy
    # Early exit: MIS <= |verts| - (any matching). If greedy meets that
    # bound with a greedy maximal matching, it is already optimal.
    used = 0
    matching = 0
    m = verts
    while m:
        lsb = m & -m
        v = lsb.bit_length() - 1
        m ^= lsb
        if (used >> v) & 1:
            continue
        nb = adj[v] & verts & ~used
        if nb:
            used |= lsb | (nb & -nb)
            matching += 1
    if best >= verts.bit_count() - matching:
        return best

    def expand(cand, size):
        nonlocal best
        # forced takes: isolated or leaf vertices
        while True:
            if not cand:
                if size > best:
                    best = size
                return
            if size + cand.bit_count() <= best:
                return
            m = cand
            forced = 0
            bv = -1
            bd = -1
            while m:
                lsb = m & -m
                v = lsb.bit_length() - 1
                d = (adj[v] & cand).bit_count()
                if d <= 1:
                    forced = v
                    break
                if d > bd:
                    bd = d
                    bv = v
                m ^= lsb
            else:
                break
            # take forced vertex v (degree <=1): remove v and its neighbour
            size += 1
            cand &= ~(adj[forced] | (1 << forced))
        # branch on max-degree vertex bv: include it, or exclude it
        expand(cand & ~(adj[bv] | (1 << bv)), size + 1)
        expand(cand & ~(1 << bv), size)

    expand(verts, 0)
    return best


def max_clique_size(cadj, k):
    # Tomita MCQ with greedy coloring bound; cadj = neighbour bitmasks
    # over vertices 0..k-1 (no self loops). Returns max clique size.
    order = sorted(range(k), key=lambda v: -cadj[v].bit_count())
    cand = (1 << k) - 1
    best = 0
    for v in order:
        if (cand >> v) & 1:
            best += 1
            cand &= cadj[v]

    def expand(cand, depth):
        nonlocal best
        verts = []
        colors = []
        p = cand
        color = 0
        while p:
            color += 1
            avail = p
            while avail:
                lsb = avail & -avail
                v = lsb.bit_length() - 1
                verts.append(v)
                colors.append(color)
                p ^= lsb
                avail &= ~lsb
                avail &= ~cadj[v]
        for i in range(len(verts) - 1, -1, -1):
            if depth + colors[i] <= best:
                return
            v = verts[i]
            new = cand & cadj[v]
            if new:
                expand(new, depth + 1)
            elif depth + 1 > best:
                best = depth + 1
            cand &= ~(1 << v)

    expand((1 << k) - 1, 0)
    return best


# Tuned on G40 p=0.5/0.6/0.7 batches: 0.45 captures the dense win
# (complement max-clique) with no measurable cost on sparse batches.
DENSE_THRESHOLD = 0.45


def comp_cover(adj, comp):
    # Minimum vertex cover of one connected component (bitmask comp).
    k = comp.bit_count()
    if k <= 2:
        return k - 1
    edges2 = 0
    m = comp
    while m:
        lsb = m & -m
        v = lsb.bit_length() - 1
        edges2 += (adj[v] & comp).bit_count()
        m ^= lsb
    if edges2 > DENSE_THRESHOLD * k * (k - 1):
        # dense: cover = k - alpha, alpha = max clique of complement
        verts = []
        m = comp
        while m:
            lsb = m & -m
            verts.append(lsb.bit_length() - 1)
            m ^= lsb
        pos = {v: i for i, v in enumerate(verts)}
        full = (1 << k) - 1
        cadj = [0] * k
        for i, v in enumerate(verts):
            nb = adj[v] & comp
            cmask = 0
            mm = comp & ~nb & ~(1 << v)
            while mm:
                lsb = mm & -mm
                cmask |= 1 << pos[lsb.bit_length() - 1]
                mm ^= lsb
            cadj[i] = cmask & full
        return k - max_clique_size(cadj, k)
    return k - mis_size(adj, comp)


def solve_graph(n, adj):
    # split into connected components over vertices with edges
    seen = 0
    total_cover = 0
    for s in range(n):
        if (seen >> s) & 1 or adj[s] == 0:
            seen |= 1 << s
            continue
        comp = 0
        stack = [s]
        seen |= 1 << s
        while stack:
            v = stack.pop()
            comp |= 1 << v
            nb = adj[v] & ~seen
            while nb:
                lsb = nb & -nb
                u = lsb.bit_length() - 1
                seen |= lsb
                stack.append(u)
                nb ^= lsb
        total_cover += comp_cover(adj, comp)
    return total_cover


def main():
    names = os.listdir('/input')
    name = names[0]
    with open('/input/' + name, 'rb') as f:
        data = f.read()
    nums = list(map(int, data.split()))
    it = iter(nums)
    t = next(it)
    out = []
    for _ in range(t):
        n = next(it)
        m = next(it)
        adj = [0] * n
        for _ in range(m):
            u = next(it)
            v = next(it)
            adj[u] |= 1 << v
            adj[v] |= 1 << u
        out.append(str(solve_graph(n, adj)))
    stem = name[:-3] if name.endswith('.in') else name
    with open('/output/' + stem + '.out', 'w') as f:
        f.write('\n'.join(out) + '\n')


if __name__ == '__main__':
    main()
