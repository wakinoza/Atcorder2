# ABC486B

import sys

# sys.setrecursionlimit(10**7)

def solve():
    it = map(int, sys.stdin.read().split())
    N, M = next(it), next(it)
    A_set = set([next(it) for _ in range(N)])
    for _ in range(M):
        X, Y = next(it), next(it)
        A_set.discard(X)
        A_set.add(Y)
    answer = sorted(list(A_set))
    print(" ".join(map(str, answer)))

if __name__ == "__main__":
    solve()

