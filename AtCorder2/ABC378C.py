# ABC378C
import sys


def solve():
    _, *A = map(int, sys.stdin.read().split())
    results = []
    dist = {}
    for index, a in enumerate(A):
        index += 1
        if not a in dist:
            results.append(-1)
        else:
            results.append(dist[a])
        dist[a] = index
    print(" ".join(map(str, results)))


if __name__ == "__main__":
    solve()

