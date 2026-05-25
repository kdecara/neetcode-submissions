class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        ans = [0] * (2*len(nums))
        # First part
        n = len(nums)
        for i in range(0, n):
            ans[i] = nums[i]
        for i in range(0, n):
            ans[i + n] = nums[i]
        return ans
        