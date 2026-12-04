class Solution:
    def rob(self, nums: List[int]) -> int:
        if not nums: 
            return 0 
        
        if len(nums) == 1: 
            return nums[0]
        
        if len(nums) == 2: 
            return max(nums[0], nums[1])

        
        memo = [0] * len(nums)
        memo2 = [0] * (len(nums) - 1)
        
        memo[-1] = nums[-1]
        memo[-2] = max(nums[-2],  nums[-1]) 

       
        memo2[-1] = nums[-2]
        memo2[-2] = max(nums[-2],  nums[-3]) 



        for i in range(len(memo) - 3, 0, -1): 
            memo[i] = max(nums[i] + memo[i + 2], memo[i + 1])

        for i in range(len(memo) - 4, -1, -1): 
            memo2[i] = max(nums[i] + memo2[i + 2], memo2[i + 1])
        
        
       
        return max(memo[0], memo[1], memo2[0], memo[1])
