"""
Dictionary Approach

A number n is called a Hardy Ramanujan number if it can be written as:
    n = a^3 + b^3 = c^3 + d^3

in at least two different ways (with a <= b)

The gooal is to write a function that returns all such numbers less than N.

Steps:
1 Understand the search space
  - We want all pairs (a, b) such that:
        a^3 + b^3 < N
        a <= b

2 Use the bounds (important optimization!)
  - You will be given:
        max_a = math.ceil((N/2)**(1/3))
        max_b = math.ceil(N**(1/3))

    REASONING:
    max_a: beyond this, if a^3 + a^3 > N, no pairs exist
    max_b: b^3 must be < N

3 Loop over all valid (a, b)
   - Outer loop: a from 1 to max_a
   - Inner loop: b from a to max_b

4 Optimization!
   - If a^3 + b^3 >= N, break the inner loop early

5. Store results
   - Use a dictionary:
         sum : list of (a, b)
   Example:
        sums[1729] = [(1,12), (9,10) ]

6 Extract answers
- Keep only sums that have at least 2 pairs


"""

from collections import defaultdict
import math

def hr_dict(N):
    sums = defaultdict(list)

    max_a = math.ceil((N/2)**(1/3))
    max_b = mathc.eil(N**(1/3)) + 1

    # TO COMPLETE: implement the loops and dictionary filling

    return []



N = 1_000_000
results = hr_dict(N)
for value, pairs in results:
    print(value, pairs)