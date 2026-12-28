class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        res = []
        candidates.sort()
        def backtrack(comb, total, idx):
            if total == target:
                res.append(comb.copy())
                return
            if idx >= len(candidates) or total > target:
                return

            comb.append(candidates[idx])
            backtrack(comb, total+candidates[idx], idx+1)
            comb.pop()
            while idx < len(candidates)-1 and candidates[idx] == candidates[idx+1]:
                idx += 1
            backtrack(comb, total, idx+1)
        backtrack([], 0, 0)
        return res