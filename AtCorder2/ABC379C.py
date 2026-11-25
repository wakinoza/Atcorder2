# ABC379C
import sys


def solve():
    it = map(int, sys.stdin.read().split())
    N, M = next(it), next(it)
    X = [next(it) for _ in range(M)]
    A = [next(it) for _ in range(M)]
    stones = list(zip(X, A))
    stones.sort(key=lambda x: x[0])

    if sum(A) != N:
        print(-1)
        return

    if stones[0][0] != 1:
        print(-1)
        return

    answer = 0
    stock_stone = stones[0][1] - 1
    current_x = stones[0][0]
    for next_x, a in stones[1:]:
        d = next_x - current_x

        if stock_stone < d - 1:
            print(-1)
            return

        answer += d * stock_stone - d * (d - 1) // 2
        stock_stone -= d - 1
        stock_stone += a - 1
        current_x = next_x

    d = N - current_x
    if stock_stone < d:
        print(-1)
        return
    answer += d * stock_stone - d * (d - 1) // 2
    print(answer)

if __name__ == "__main__":
    solve()
