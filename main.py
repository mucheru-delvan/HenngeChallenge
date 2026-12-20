#My code is a test-case processing program written in Python.
#  Its purpose is to read multiple lists of integers, identify the non-positive numbers (zero and negative numbers), 
# raise each of them to the fourth power, and calculate their sum.
import sys

#An integer x, representing the expected number of elements.
#A list of integers ys.



def solve_case(x, ys):
    if len(ys) != x:
        return -1
    return sum(map(lambda y: y ** 4, filter(lambda y: y <= 0, ys)))


def read_cases(n):
    if n == 0:
        return []
    x = int(sys.stdin.readline())
    ys = list(map(int, sys.stdin.readline().split()))
    return [solve_case(x, ys)] + read_cases(n - 1)


def main():
    n = int(sys.stdin.readline())
    results = read_cases(n)
    print("\n".join(map(str, results)))


if __name__ == "__main__":
    main()