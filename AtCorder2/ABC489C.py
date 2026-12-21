# ABC489C
import sys
from bisect import bisect_left, bisect_right


def solve():
    it = map(int, sys.stdin.read().split())
    N, Q = next(it), next(it)

    L_list = []
    R_list = []

    for _ in range(N):
        L, R = next(it), next(it)
        L_list.append(L)
        R_list.append(R)

    L_list.sort()
    R_list.sort()

    results = []

    for _ in range(Q):
        S, E = next(it), next(it)

        already_finished = bisect_right(R_list, S)
        not_started = N - bisect_left(L_list, E)

        results.append(already_finished + not_started)

    print("\n".join(map(str, results)))


if __name__ == "__main__":
    solve()