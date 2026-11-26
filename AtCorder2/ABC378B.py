# ABC378B
import sys


def solve():
    it = map(int, sys.stdin.read().split())
    N = next(it)
    qr = [(next(it), next(it)) for _ in range(N)]
    Q = next(it)
    results = []
    for _ in range(Q):
        t, d = next(it) - 1, next(it)
        q, r = qr[t][0], qr[t][1]
        current_mod = d % q
        current_quotient = d // q
        answer = 0
        if current_mod <= r:
            answer = current_quotient * q + r
        else:
            answer = (current_quotient + 1) * q + r
        results.append(answer)
    print("\n".join(map(str, results)))


if __name__ == "__main__":
    solve()

