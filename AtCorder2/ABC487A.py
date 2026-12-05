# ABC487A
import sys

def solve():
    A, B = map(int, input().split())
    print("A" if A * 2.54 > B else "B")
    print()

if __name__ == "__main__":
    solve()

