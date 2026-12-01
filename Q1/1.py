import numpy as np
from collections import Counter
import math

with open("input.txt", 'r') as f:
    num = f.read().splitlines()

freq = dict(Counter(num))
sorted_freq = dict(sorted(freq.items(), key=lambda item: item[1], reverse=True))
sorted_freq_keys = list(sorted_freq.keys())
print(math.prod(int(x) for x in sorted_freq_keys[:3]))