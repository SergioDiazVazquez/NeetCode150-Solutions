from typing import List
class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l, r = 0, len(heights) - 1
        maxArea = 0
        while l < r:
            b = r - l
            h = min(heights[l], heights[r])
            newMaxArea = b * h
            if newMaxArea > maxArea:
                maxArea = newMaxArea
            if heights[l] > heights[r]:
                r -= 1
            else:
                l += 1
        return maxArea
