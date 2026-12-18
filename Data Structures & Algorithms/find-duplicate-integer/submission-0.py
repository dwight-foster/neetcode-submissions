class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        seen = {}
        for num in nums:
            if seen.get(num, 0) == 0:
                seen[num] = 1
            else: 
                return num

        return num