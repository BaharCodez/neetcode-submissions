class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # use hash set for every wordcehck if ourset  contains it by also going thorugh our set
        # put the key of the hash maop as the sorted word sort out wrod and check againts ahsh map if it matched append the word if not move to next word else append to hashmap
        groups = defaultdict(list)
        
        for num in strs:
            count = [0] *26
            for c in num:
                count[ord(c) - ord("a")] +=1

            groups[tuple(count)].append(num)
        return list(groups.values())