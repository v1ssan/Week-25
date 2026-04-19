"""
You are given a list of words. Group them by their first letter

STEPS
1  Create a defaultdict where each key maps to a list 
2  Loop through the words
3  Use the first letter of each word as the key
4  Append the word to the corresponding list

Example:
Input:
["apple", "banana", "apricot", "blueberry", 'cherry']

Output:
{
    'a': ['apple', 'apricot'],
    'b': ['banana', 'blueberry'],
    'c': ['cherry']
}
"""

from collections import defaultdict

words = ["apple", "banana", "apricot", "blueberry", "cherry"]


