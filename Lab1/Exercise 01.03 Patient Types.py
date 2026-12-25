"""Patient Types"""

def find_unique(patients, idx, seen):
    if idx == len(patients):
        return seen
    if patients[idx] not in seen:
        seen.append(patients[idx])
    return find_unique(patients, idx + 1, seen)


def main():
    n = int(input())
    patients = input().split()
    unique_types = find_unique(patients, 0, [])
    print(len(unique_types))
    print(" ".join(unique_types))


main()
