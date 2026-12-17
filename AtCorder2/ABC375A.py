# ABC375A
import sys


def solve():
    N = int(input())
    S = input()
    answer = 0
    for i in range(N - 2):
        if S[i] == "#" and S[i + 1] == "." and S[i + 2] == "#":
            answer += 1
    print(answer)

if __name__ == "__main__":
    solve()
