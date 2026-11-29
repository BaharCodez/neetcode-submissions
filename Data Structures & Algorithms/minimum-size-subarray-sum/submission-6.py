class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        
        smallest = 0
        i = 0
        j = 0
        arr_total = nums[i]
        while i < len(nums):
            
            if arr_total < target and j <len(nums)-1:
                j+=1
                arr_total += nums[j]
            elif arr_total >= target:
                length = j-i+1
                print(i, j)
                if smallest == 0:
                    smallest = length
                smallest = min(length,smallest)
                arr_total -= nums[i]
                i +=1

            else:
                return smallest

        return smallest