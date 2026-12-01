from collections import Counter
from math import prod


with open("input.txt") as file:
    lines = file.buffer.read().splitlines()

result = prod([int(num) for num, _ in Counter(lines).most_common()[:-4:-1]])

print(result)
