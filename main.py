#!/usr/bin/env python3
"""Shortest Path Blitz — fastest exact SSSP solver.

Reads one case from /input/<id>.in, writes answers to /output/<id>.out.
Input:  N M Q, then M lines "u v w" (directed, w >= 0), then Q lines "s t".
Output: Q lines, exact min total weight from s to t, or -1 if unreachable.

Speed plan: one Dijkstra (heapq) per distinct query source, early stop as
soon as every target of that source is settled; CSR adjacency built with
counting sort; all ints parsed in one C-speed pass; touched-node reset of
the distance array so repeated sources stay cheap.
"""

import os
import sys
from heapq import heappush, heappop

INF = 1 << 62


def main():
    # The harness mounts /input and /output: in docker they are literal
    # paths, under the local process driver they arrive as env vars.
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or os.environ.get("SPB_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("SPB_OUTPUT_DIR", "/output")

    names = os.listdir(in_dir)
    # The harness places exactly one case file in /input.
    name = names[0]
    case_id = name[:-3] if name.endswith(".in") else name.rsplit(".", 1)[0]

    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()

    nums = list(map(int, data.split()))
    it = iter(nums)
    n = next(it)
    m = next(it)
    q = next(it)

    # --- Build CSR adjacency with counting sort (two passes over edges). ---
    out_deg = [0] * n
    edges_u = [0] * m
    edges_v = [0] * m
    edges_w = [0] * m
    for i in range(m):
        u = next(it)
        v = next(it)
        w = next(it)
        edges_u[i] = u
        edges_v[i] = v
        edges_w[i] = w
        out_deg[u] += 1

    start = [0] * (n + 1)
    s = 0
    for i in range(n):
        s += out_deg[i]
        start[i + 1] = s
    # start[i] is now the offset of node i's outgoing edges.
    nbr = [0] * m
    wgt = [0] * m
    cur = start[:-1][:]  # write cursor per node
    for i in range(m):
        u = edges_u[i]
        p = cur[u]
        cur[u] = p + 1
        nbr[p] = edges_v[i]
        wgt[p] = edges_w[i]

    # --- Group queries by source. ---
    queries = [0] * (2 * q)
    for i in range(q):
        queries[2 * i] = next(it)
        queries[2 * i + 1] = next(it)

    by_src = {}
    for qi in range(q):
        src = queries[2 * qi]
        tgt = queries[2 * qi + 1]
        lst = by_src.get(src)
        if lst is None:
            by_src[src] = [qi]
        else:
            lst.append(qi)

    answers = [-1] * q
    dist = [INF] * n
    touched = []

    for src, qidxs in by_src.items():
        # Targets still unsettled for this source; duplicates share the answer.
        need = {}
        for qi in qidxs:
            t = queries[2 * qi + 1]
            lst = need.get(t)
            if lst is None:
                need[t] = [qi]
            else:
                lst.append(qi)
        remaining = len(need)

        dist[src] = 0
        touched.append(src)
        heap = [(0, src)]
        push = heappush
        pop = heappop
        while heap and remaining:
            d, u = pop(heap)
            if d != dist[u]:
                continue
            if u in need:
                for qi in need[u]:
                    answers[qi] = d
                del need[u]
                remaining -= 1
                if not remaining:
                    break
            du = d
            for p in range(start[u], start[u + 1]):
                v = nbr[p]
                nd = du + wgt[p]
                if nd < dist[v]:
                    if dist[v] == INF:
                        touched.append(v)
                    dist[v] = nd
                    push(heap, (nd, v))

        # Reset only the nodes this source touched.
        for node in touched:
            dist[node] = INF
        touched.clear()

    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, case_id + ".out"), "w") as f:
        f.write("\n".join(str(a) for a in answers))
        if q:
            f.write("\n")


if __name__ == "__main__":
    main()
