# ABC377C
import sys


def solve():
    it= map(int, sys.stdin.read().split())
    N, M = next(it), next(it)
    attack_point = set()
    add = [(2, 1), (1, 2), (-1, 2), (-2, 1), (-2, -1), (-1, -2), (1, -2), (2, -1)]
    for _ in range(M):
        a, b = next(it) - 1, next(it) - 1
        attack_point.add((a, b))
        for add_a, add_b in add:
            next_a = a + add_a
            next_b = b + add_b
            if 0 <= next_a <= N - 1 and 0 <= next_b <= N - 1:
                attack_point.add((next_a, next_b))
    answer = N * N - len(attack_point)
    print(answer)

if __name__ == "__main__":
    solve()

