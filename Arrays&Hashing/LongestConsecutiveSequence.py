from typing import List
from collections import defaultdict

class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(set(nums)) == 0:
            return 0
        elif len(set(nums)) == 1:
            return 1
        sequences = defaultdict(set)
        nums_sorted = sorted(list(set(nums)))
        i = 0
        j = 0
        while i < len(nums_sorted) -1:
            
            if(nums_sorted[i] == nums_sorted[i+1] - 1):
                sequences[j].add(nums_sorted[i])
                sequences[j].add(nums_sorted[i+1])
            else:
                j += 1
                sequences[j].add(nums_sorted[i+1])
            i += 1

        return max(len(v) for v in sequences.values())
    
