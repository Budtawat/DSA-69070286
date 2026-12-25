"""Lab 01.02 - Max…Min…Avg"""

import json


def find_stats(scores):
    highest = scores[0]
    lowest = scores[0]
    total = 0

    for num in scores:
        if num > highest:
            highest = num
        if num < lowest:
            lowest = num
        total += num

    average = total / len(scores)
    return (round(highest, 2), round(lowest, 2), round(average, 2))


def main():
    my_list = json.loads(input())
    print(find_stats(my_list))


main()
