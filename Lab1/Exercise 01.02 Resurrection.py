"""Resurrection"""

def eliminate(people: list[int], left_to_right: bool) -> list[int]:
    if not people:
        return []
    if left_to_right:
        return people[1::2]
    return people[::-1][1::2][::-1]


def simulate(people: list[int], x: int, left_to_right: bool = True) -> list[int]:
    if x == 0 or not people:
        return people
    remaining = eliminate(people, left_to_right)
    return simulate(remaining, x - 1, not left_to_right)


def main():
    n = int(input())
    people = list(map(int, input().split()))
    x = int(input())
    t = int(input())
    print(simulate(people, x))


if __name__ == "__main__":
    main()
