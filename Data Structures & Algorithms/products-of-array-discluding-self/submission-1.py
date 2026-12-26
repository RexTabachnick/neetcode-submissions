class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix = [0] * len(nums)
        suffix = [0] * len(nums)
        final = [1] * len(nums)
        for i in range(len(nums)):
            if i == 0:
                prefix[i] = 1
            elif i == 1:
                prefix[i] = nums[i-1]
            else:
                prefix[i] = prefix[i-1] * nums[i-1]
        
        for j in range(len(nums) - 1, -1, -1):
            if j == len(nums) - 1:
                suffix[j] = 1
            elif j == len(nums) - 2:
                suffix[j] = nums[j+1]
            else:
                suffix[j] = suffix[j+1] * nums[j+1]
        
        for num in range(len(nums)):
            final[num] = prefix[num] * suffix[num]
        
        return final