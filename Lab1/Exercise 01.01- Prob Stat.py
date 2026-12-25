"""Prob stat"""

def main():
    scores = [int(input()) for _ in range(4)]
    print(sum(scores) - min(scores))


main()
