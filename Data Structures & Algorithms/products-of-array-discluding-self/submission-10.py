class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        output = []
         
        # get prefix into output array
        running_product = 1
        for num in nums:
            output.append(running_product)
            running_product *= num
        
        # get suffix into output array
        running_product = 1
        for i in range(len(nums) -1, -1, -1):
            output[i] *= running_product
            running_product *= nums[i]
        
        return output
            