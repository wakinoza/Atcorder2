# ABC489B
import sys


def solve():
    it = map(int, sys.stdin.read().split())
    _, M = next(it), next(it)
    match_set = set()
    for _ in range(M):
        A, B = next(it), next(it)
        if A > B :
            match_set.add(str(B) + "-" + str(A))
        elif B > A:
            match_set.add(str(A) + "-" + str(B))
    print(len(match_set))

if __name__ == "__main__":
    solve()