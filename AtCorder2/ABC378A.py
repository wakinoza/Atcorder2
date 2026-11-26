# ABC378A
import sys


def solve():
    A = list(map(int, input().split()))
    A.sort()
    if A[0] == A[1] == A[2] == A[3]:
        print(2)
        return

    if A[0] == A[1] == A[2] or A[1] == A[2] == A[3]:
        print(1)
        return

    if A[0] == A[1] and A[2] == A[3]:
        print(2)
        return

    if A[0] == A[1] or A[1] == A[2] or A[2] == A[3]:
        print(1)
        return
    
    print(0)

if __name__ == "__main__":
    solve()

