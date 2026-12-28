class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        res = []
        seen = {}
        candidates.sort()
        def backtrack(comb, total, idx):
            if total == target and not seen.get(tuple(comb), 0):
                res.append(comb.copy())
                return
            if idx >= len(candidates) or total > target:
                return

            comb.append(candidates[idx])
            if not seen.get(tuple(comb), 0):
                backtrack(comb, total+candidates[idx], idx+1)
                seen[tuple(comb)] = 1
            comb.pop()

            backtrack(comb, total, idx+1)
        backtrack([], 0, 0)
        return res