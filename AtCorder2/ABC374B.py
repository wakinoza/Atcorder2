# ABC374B
import sys


def solve():
    S = input()
    T = input()
    answer = 0
    last_index = min(len(S), len(T))
    if len(S) != len(T) :
        answer = last_index + 1
    for i in range(last_index):
        if S[i] != T[i]:
            answer = i + 1
            break
    print(answer)

if __name__ == "__main__":
    solve()
