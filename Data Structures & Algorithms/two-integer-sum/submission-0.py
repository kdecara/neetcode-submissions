class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        return self.better_way(nums, target)

    def better_way(self, nums: List[int], target: int) -> List[int]:
        bank = dict()
        arr = list()
        for i in range(len(nums)):
            bank[nums[i]] = i

        for j in range(len(nums)):
            need = target - nums[j]
            if need in bank and bank[need] != j:
                return [j, bank[need]]  # return indices
        return []        
    
    def brute(self, nums: List[int], target: int) -> List[int]:
        arr = list()
        for i in range(0, len(nums)):
            for j in range(0, len(nums)):
                if nums[i] + nums[j] == target:
                    arr.append(i)
                    arr.append(j)
                    return arr
        