class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:

        # Instantcly intution says hash map because we its about sum totals. Cant use hash set as we need order. 
        # We could add each number we get and as we traverse we would want to find subarrays that would total k- number 
        # Brute force solution would be check every number with every other number.
        
        # for i less than length 

        # j set to 1 more than i and bound below length

        # if the sub arrary made by j is == k increase counter

        dict = {} # initalisew our prefix sums
        total =0
        counter = 0

        for num in nums:
            total += num
            if total == k: # firstly add to counter if summing totals
                counter +=1 
            if (total - k) in dict:
                # checks dic for prefix sum by adding its counter val
                counter += dict[total-k]
            
            if total in dict:
                dict[total] +=1
            else:
                dict[total] = 1




        return counter
            

        
        