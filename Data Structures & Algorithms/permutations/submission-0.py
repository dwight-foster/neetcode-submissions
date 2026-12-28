class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []
        def backtrack(permutation, picked, idx):
            if len(permutation) == len(nums) or idx >= len(nums):
                res.append(permutation.copy())
                return

            for i in range(len(picked)):
                if not picked[i]:
                    picked[i] = True
                    permutation.append(nums[i])
                    backtrack(permutation, picked, idx+1)
                    permutation.pop()
                    picked[i] = False
                
 
        backtrack([],[False for _ in range(len(nums))], 0)
        return res