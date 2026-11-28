# ABC486A
import sys

# sys.setrecursionlimit(10**7)

def solve():
    n = int(input())
    s = input()
    answer = []
    for letter in s:
        if letter == "A":
            answer.append("Alpha")
        elif letter == "B":
            answer.append("Bravo")
        elif letter == "C":
            answer.append("Charlie")
    print(" ".join(answer))

if __name__ == "__main__":
    solve()

