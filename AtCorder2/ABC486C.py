# ABC486C
import sys

# sys.setrecursionlimit(10**7)

def solve():
    N, K = map(int, input().split())
    S = input()
    answer = 0
    for i in range(K):
        on_light = False
        for j in range(i, N, K):
            if not on_light and S[j] == "o":
                answer += 1
                on_light = True
            elif S[j] == ".":
                on_light = False
    print(answer)

if __name__ == "__main__":
    solve()
