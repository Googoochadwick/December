from collections import Counter
import math
fnum = []
with open('day1.txt') as f:
    data = list(int(x) for x in f.read().strip().splitlines())
    counts = Counter(data)
    top_numbers = counts.most_common(3)  
    for num, count in top_numbers:
        print(f"Number {num} appears {count} times.")
        fnum.append(num)

    print(math.prod(fnum))

n = 3
least_common_n = [num for num, count in counts.most_common()[:-n-1:-1]]  # Output: [5, 1]
print(f"Least common {n} numbers: {least_common_n}")
print(math.prod(least_common_n))