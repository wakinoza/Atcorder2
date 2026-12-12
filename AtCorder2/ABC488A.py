# ABC488A
import sys


def solve():
    S = input()
    T = input()
    U = input()
    answer = "No"
    if S[0] == U[0] and T[0] == U[1]:
        answer = "Yes"
    if S[1] == U[0] and T[0] == U[1]:
        answer = "Yes"
    if S[0] == U[0] and T[1] == U[1]:
        answer = "Yes"
    if S[1] == U[0] and T[1] == U[1]:
        answer = "Yes"
    print(answer)

if __name__ == "__main__":
    solve()

