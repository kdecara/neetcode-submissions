class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        output = self.no_div_sol(nums)
        return output 

    def no_div_sol(self, nums: List[int]) -> List[int]:
        #left = product of everything left of i
        #right = product of everything right of i
        left = [0] * len(nums)
        right = [0] * len(nums)
        output = [0] * len(nums)
        prod = 1
        for i in range(len(nums)):
            # add prod to left
            # update prod
            left[i] = prod
            prod = prod * nums[i]
        prod = 1
        for i in range(len(nums) - 1, -1, -1):
            #add prod to right
            #update prod
            right[i] = prod
            prod = prod * nums[i]
        # generate output
        for i in range(len(output)):
            output[i] = left[i] * right[i]
        return output


    def division_sol(self, nums: List[int]) -> List[int]:
        zeroes = set()
        output = [0] * len(nums)
        prod = 1
        for i in range(len(nums)):
            if nums[i] == 0:
                zeroes.add(i)
            #elif nums[i] != 0:
            else:
                prod = prod * nums[i]
        
        # print("prod: ", prod)
        # print("nums: ", nums)
        for i in range(len(nums)):
            image = None
            if len(zeroes) > 0 and i not in zeroes:
                image = 0
                # print("case 1")
            elif len(zeroes) > 1:
                image = 0
            elif len(zeroes) == len(nums):
                image = 0
            elif nums[i] == 0:
                image = prod
                # print("case 2")
            else:
                image = prod//nums[i]
                # print("case 3")

            output[i] = image

            # print("Output: ", output)
        
        return output

            
        
    def brute_force_sol(self, nums: List[int]) -> List[int]:
        output = [0] * len(nums)
        for i in range(len(nums)):
            product = 1
            for j in range(len(nums)):
                if j != i:
                    product = product * nums[j]
            output[i] = product
        print(output)
        return output
