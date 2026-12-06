class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        max_prod = min_prod = best = nums[0]
        for x in nums[1:]:
            candidates = (x, max_prod * x, min_prod * x)
            max_prod, min_prod = max(candidates),          min(candidates)
            best = max(best, max_prod)
        return best