class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        out = []
        def backtrack(subset, idx):
            if idx >= len(nums):
                out.append(subset)
                return

            backtrack(subset, idx+1)
            backtrack(subset + [nums[idx]], idx+1)
        backtrack([], 0)
        return out