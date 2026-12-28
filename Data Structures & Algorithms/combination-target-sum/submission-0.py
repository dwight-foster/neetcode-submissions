class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        def backtrack(comb, total, idx):
            if total == target:
                res.append(comb.copy())
                return
            if idx >= len(nums) or total > target:
                return
            comb.append(nums[idx])
            backtrack(comb, total+nums[idx], idx)
            comb.pop()
            backtrack(comb, total, idx+1)
        backtrack([], 0, 0)
        return res