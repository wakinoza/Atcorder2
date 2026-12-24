# ABC373A
import sys


def solve():
    S = sys.stdin.read().split()
    answer = 0
    for i in range(12):
        if len(S[i]) == i + 1:
            answer += 1
    print(answer)


if __name__ == "__main__":
    solve()
