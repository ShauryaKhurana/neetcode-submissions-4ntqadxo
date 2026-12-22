from collections import defaultdict




class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hashm = defaultdict(list)
        out = []
        

        for st in strs:
            lst = [0]*26
            for ch in st:
                lst[ord(ch)-ord("a")] += 1
            hashm[tuple(lst)].append(st)


        for group in hashm:
            out.append(hashm[group])

        return out







            


        
        