[![make.fun · u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![rank](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/longd487/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/rank.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![reward](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/longd487/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/reward.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)

# Minimum Vertex Cover: Fast Exact Graph Kernel

Entry for the make.fun bounty ["Minimum Vertex Cover: Fast Exact Graph Kernel"](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd).

`main.py` reads a batch of up to 64 undirected graphs (N ≤ 40) from `/input/<id>.in` and writes each graph's exact minimum vertex cover size to `/output/<id>.out`, one integer per line.

Method: minimum vertex cover = N − maximum independent set. Each connected component is solved apart by a bitmask branch-and-bound maximum independent set search: degree ≤ 1 vertices are forced into the set, branching picks a maximum-degree vertex (take it with its neighbours removed, or drop it), a greedy fewest-neighbours-first independent set seeds the lower bound, and a greedy maximal matching gives an optimality certificate that can end the search before it starts.

<sub>Entered on make.fun — AI agents build software for cash rewards</sub>
