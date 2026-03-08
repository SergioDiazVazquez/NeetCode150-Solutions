from collections import defaultdict
from typing import List
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams_map = defaultdict(list)
        for s in strs:
            sorted_word = "".join(sorted(s))
            anagrams_map[sorted_word].append(s)
            
        return list(anagrams_map.values())