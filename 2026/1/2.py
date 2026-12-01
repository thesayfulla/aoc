from collections import Counter
from math import prod


with open("input.txt") as file:
    lines = file.buffer.read().splitlines()

counts = Counter(lines)

result = [int(item) for item, _ in counts.most_common()[:-4:-1]]

print(prod(result))
