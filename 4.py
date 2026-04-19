"""
Heap approach (Optional, you can skip this one)

In this version, we will generate all values of:
    a^3 + b^3 (with a <= b)
in sorted order using a min heap

Idea:
For each fixed a, the sequence:
    (a,a), (a,a+1), (a,a+2), ...
produces increasing values of a^3 + b^3

So we have many sorted sequences, one per a.
We use a heap to merge them efficiently

Steps:
1 Initialize the heap
   - For each a in [1, max_a):
         push (a^3 + a^3, a, a)

  - This represents the smallest pair for each a

2 Process the heap
  - Repeatedly pop the smallest (sum, a, b)

3 Detect duplicates
   - Keep track of the previous sum
  - If the current sum equals the previous one:
        we found multiple representations

4 Advance the sequence
   - After popping (a, b), push:
         (a, b+1)

  - This moves forward in that sequence

5 Stop when sums >= N

Hints:
- Store tuples: (sum, a, b)
- Keep a list of pairs for the current sum
- When the sum changes, check if the previous one had >= 2 pairs

REASONING:
- The heap always gives the smallest available sum
- So equal sums appear consecutively
j
"""

import heapq
import math

def hr_heap(N):
    max_a = math.ceil((N/2)**(1/3))     
    max_b = math.ceil(N**(1/3)) + 1

    heap = []

    # TO COMPLETE: initialize heap with (a^3 + a^3, a, a)

    prev_sum = None
    prev_pairs = []
    results = []

    # TO COMPLETE: process heap

    return results


results = hr_heap(1_000_000)
for value, pairs in results:
    print(value, pairs)