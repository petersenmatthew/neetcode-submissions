class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        left_to_right = []
         
        for num in nums:
            if len(left_to_right) == 0:
                left_to_right.append(num)
            else:
                left_to_right.append(left_to_right[-1] * num)
        
        right_to_left = []
        for num in reversed(nums):
            if len(right_to_left) == 0:
                right_to_left.append(num)
            else:
                right_to_left.append(right_to_left[-1] * num)
        right_to_left.reverse()
        #print(nums)
        #print(left_to_right)
        #print(right_to_left)
        output = []
        for index, num in enumerate(nums):
            if index == 0:
                output.append(right_to_left[index + 1])
            elif index == len(nums) - 1:
                output.append(left_to_right[index - 1])
            else:
                output.append(left_to_right[index-1] * right_to_left[index+1])
        return output
    