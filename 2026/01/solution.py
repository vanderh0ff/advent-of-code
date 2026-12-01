import heapq
from collections import Counter

nums = []
with open('input') as f:
    nums = list(map(int, f.readlines()))
    
test_nums = [57 , 57 , 55 , 57 , 76 , 78 , 57 , 45 , 43 , 78 , 43 , 76 , 43 , 78 , 57 , 45 , 57 , 76 , 43 , 43 , 76]
counts = Counter(nums)
# Build max-heap using (-count, value) tuples
max_heap = [(-freq, val) for val, freq in counts.items()]
min_heap = [(freq, val) for val, freq in counts.items()]
heapq.heapify(max_heap)
heapq.heapify(min_heap)

# Pop the most frequent element
total = 1 
other_total = 1
for i in range(3): 
    neg_freq, top_val = heapq.heappop(max_heap)
    freq, bot_val = heapq.heappop(min_heap)
    other_total = other_total * bot_val
    total = total * top_val
print(total)
print(other_total)

