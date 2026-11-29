class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        # Output is the overlapping ontervals
        # so we look at smallest and largest of each interval. Compare the largest and the smallest. If the other 2 overlap then we merge that one becoming its lrgest and smallest

        # constraints is o(n) time
        # brute force would be to check each number against every other number making it o(n^2)
        # because nlogn n time solution we should firast sort itand while the first is the same  pick the on ewith the lkargest second and once that done move t the seocnd value and iof the frist calue is smaller than the largest of the one before tehn use the earlier number and the max of the 2

        #  a more optimised solution would check it once though checking 
        # process of comparison would be check fridst against second and if overlaps obs merge and then cthe current again with the next 
        intervals.sort()
        i = 0

        while i < len(intervals) -1 :
            j = i+1
            if intervals[j][0] <= intervals[i][1]:
                r = max(intervals[i][1], intervals[j][1])
                l = min(intervals[i][0], intervals[j][0])
                intervals.pop(j)
                intervals[i] = [l,r]
            else:
                i +=1
        return intervals


            
        