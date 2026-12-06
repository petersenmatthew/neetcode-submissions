class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums_set = set(nums)
        best = 0
        for num in nums:
            # start of sequence
            if num - 1 in nums_set:
                continue
            else:
                count = 1
                best = max(best, count)
                while num + 1 in nums_set:
                    count +=1
                    num+=1
                    best = max(best, count)
        
        return best